<?php
// Probni uvoz objava s postojeće stranice (javni WP REST API) u lokalni WordPress.
// Ulaz: ../_podaci/objave-5.json (dohvaćeno: https://rea-sjever.hr/wp-json/wp/v2/posts?per_page=5&_embed=wp:featuredmedia,wp:term)
// Pokretanje: php uvoz.php [--slike]   (--slike preuzima istaknute slike s rea-sjever.hr)
if ( PHP_SAPI !== 'cli' ) { exit; }
$_SERVER['HTTP_HOST'] = 'localhost:8881'; $_SERVER['REQUEST_URI'] = '/';
require __DIR__ . '/wp/wp-load.php';
require_once ABSPATH . 'wp-admin/includes/media.php';
require_once ABSPATH . 'wp-admin/includes/file.php';
require_once ABSPATH . 'wp-admin/includes/image.php';
wp_set_current_user( 1 );

$slike  = in_array( '--slike', $argv, true );
$objave = json_decode( file_get_contents( __DIR__ . '/../_podaci/objave-5.json' ), true );
$mapa   = []; // stari ID => novi ID

foreach ( $objave as $o ) {
	$postoji = get_posts( [ 'post_type' => 'post', 'meta_key' => '_rea_stari_id', 'meta_value' => $o['id'], 'lang' => '', 'fields' => 'ids' ] );
	if ( $postoji ) { $mapa[ $o['id'] ] = $postoji[0]; echo "preskočeno (već uvezeno) {$o['id']}\n"; continue; }

	$jezik = str_contains( $o['link'], '/en/' ) ? 'en' : 'hr'; // REST ne izlaže Polylang jezik; izvodi se iz URL-a
	$kategorije = [];
	foreach ( $o['_embedded']['wp:term'][0] ?? [] as $t ) {
		$postojeca = get_term_by( 'slug', $t['slug'], 'category' );
		$id = $postojeca ? $postojeca->term_id : wp_insert_term( html_entity_decode( $t['name'] ), 'category', [ 'slug' => $t['slug'] ] )['term_id'];
		if ( function_exists( 'pll_set_term_language' ) ) { pll_set_term_language( $id, $jezik ); }
		$kategorije[] = $id;
	}
	$novi = wp_insert_post( [
		'post_type'     => 'post',
		'post_status'   => 'publish',
		'post_title'    => html_entity_decode( $o['title']['rendered'], ENT_QUOTES ),
		'post_name'     => $o['slug'],
		// Objave od 2022. su uglavnom Gutenberg: rendered HTML zadržava wp-block klase, a urednik ga otvara kao "klasični" blok
		// dok se ne pretvori. Za pune blokove u migraciji treba content.raw (traži prijavu) ili WXR izvoz iz postojećeg WP-a.
		'post_content'  => $o['content']['rendered'],
		'post_excerpt'  => wp_strip_all_tags( $o['excerpt']['rendered'] ),
		'post_date'     => $o['date'],
		'post_date_gmt' => $o['date_gmt'],
		'post_category' => $kategorije,
		'meta_input'    => [ '_rea_stari_id' => $o['id'], '_rea_stari_url' => $o['link'] ],
	], true );
	if ( is_wp_error( $novi ) ) { echo 'GREŠKA ' . $novi->get_error_message() . "\n"; continue; }
	if ( function_exists( 'pll_set_post_language' ) ) { pll_set_post_language( $novi, $jezik ); }
	$mapa[ $o['id'] ] = $novi;

	if ( $slike && ! empty( $o['_embedded']['wp:featuredmedia'][0]['source_url'] ) ) {
		$m = $o['_embedded']['wp:featuredmedia'][0];
		$att = media_sideload_image( $m['source_url'], $novi, $m['alt_text'] ?? '', 'id' );
		if ( ! is_wp_error( $att ) ) {
			set_post_thumbnail( $novi, $att );
			if ( empty( $m['alt_text'] ) ) { echo "  upozorenje: istaknuta slika bez alt teksta ({$m['source_url']})\n"; }
		} else { echo '  slika: ' . $att->get_error_message() . "\n"; }
	}
	echo "uvezeno {$o['id']} -> $novi [$jezik] {$o['slug']}\n";
}

// Prijevodni parovi: REST ih ne izlaže, pa se zadaju ručno (ili iz WXR izvoza / baze postojeće stranice).
$parovi = [ [ 'hr' => 13029, 'en' => 13036 ] ]; // REDESIGN završna konferencija, isti dan objave
if ( function_exists( 'pll_save_post_translations' ) ) {
	foreach ( $parovi as $p ) {
		if ( isset( $mapa[ $p['hr'] ], $mapa[ $p['en'] ] ) ) {
			pll_save_post_translations( [ 'hr' => $mapa[ $p['hr'] ], 'en' => $mapa[ $p['en'] ] ] );
			echo "povezan prijevod {$p['hr']} <-> {$p['en']}\n";
		}
	}
}
// Preusmjeravanja: stari URL -> novi URL (ulaz za plan 301 preusmjeravanja).
$csv = fopen( __DIR__ . '/preusmjeravanja-uzorak.csv', 'w' );
fputcsv( $csv, [ 'stari_url', 'novi_url', 'napomena' ], ';' );
foreach ( $mapa as $stari => $novi ) {
	// get_permalink() u CLI-ju ne prolazi Polylangove filtre, pa se putanja slaže kao na webu: [/en]/<kategorija>/<slug>/
	$jez = function_exists( 'pll_get_post_language' ) ? pll_get_post_language( $novi ) : 'hr';
	$kat = get_the_category( $novi )[0]->slug ?? 'vijesti';
	$put = ( 'en' === $jez ? '/en' : '' ) . '/' . $kat . '/' . get_post_field( 'post_name', $novi ) . '/';
	$staro = get_post_meta( $novi, '_rea_stari_url', true );
	fputcsv( $csv, [ $staro, home_url( $put ), wp_parse_url( $staro, PHP_URL_PATH ) === $put ? 'ista putanja' : 'treba 301' ], ';' );
}
fclose( $csv );
echo "Gotovo: " . count( $mapa ) . " objava.\n";
