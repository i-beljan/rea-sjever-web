<?php
/**
 * Plugin Name: REA Sjever – sadržajni model (spike)
 * Description: Tipovi sadržaja (projekt, dokument), taksonomija vrste dokumenta, ograničenje blokova za urednike, Schema.org i uklanjanje nepotrebnih skripti. Spike za ADR-007, nije produkcijski kod.
 * Version: 0.1.0
 */

defined( 'ABSPATH' ) || exit;

/* 1. Tipovi sadržaja ---------------------------------------------------- */
add_action( 'init', function () {
	register_post_type( 'projekt', [
		'label'        => 'Projekti',
		'labels'       => [ 'singular_name' => 'Projekt', 'add_new_item' => 'Dodaj projekt' ],
		'public'       => true,
		'show_in_rest' => true,
		'has_archive'  => 'projekti',
		'rewrite'      => [ 'slug' => 'projekti' ],
		'menu_icon'    => 'dashicons-portfolio',
		'supports'     => [ 'title', 'editor', 'excerpt', 'thumbnail', 'revisions' ],
		// Predložak: urednik dobiva unaprijed složenu strukturu i ne može je razbiti.
		'template'      => [
			[ 'core/paragraph', [ 'placeholder' => 'Kratki opis projekta (2–3 rečenice)…' ] ],
			[ 'core/heading', [ 'content' => 'Ciljevi', 'level' => 2 ] ],
			[ 'core/list' ],
			[ 'core/heading', [ 'content' => 'Rezultati', 'level' => 2 ] ],
			[ 'core/paragraph' ],
		],
		'template_lock' => 'insert',
	] );

	register_post_type( 'dokument', [
		'label'        => 'Dokumenti',
		'labels'       => [ 'singular_name' => 'Dokument', 'add_new_item' => 'Dodaj dokument' ],
		'public'       => true,
		'show_in_rest' => true,
		'has_archive'  => 'dokumenti',
		'rewrite'      => [ 'slug' => 'dokumenti' ],
		'menu_icon'    => 'dashicons-media-document',
		'supports'     => [ 'title', 'excerpt', 'revisions', 'custom-fields' ],
	] );

	register_taxonomy( 'vrsta_dokumenta', [ 'dokument' ], [
		'label'             => 'Vrsta dokumenta',
		'hierarchical'      => true,
		'show_in_rest'      => true,
		'show_admin_column' => true,
		'rewrite'           => [ 'slug' => 'dokumenti/vrsta' ],
	] );

	// Strukturirana polja dokumenta (bez ACF-a): godina, datum objave, PDF.
	foreach ( [
		'rea_godina'       => [ 'type' => 'integer', 'description' => 'Godina na koju se dokument odnosi' ],
		'rea_datum_objave' => [ 'type' => 'string',  'description' => 'Datum objave (YYYY-MM-DD), važno za javnu nabavu' ],
		'rea_pdf_id'       => [ 'type' => 'integer', 'description' => 'ID PDF-a u medijskoj biblioteci' ],
	] as $kljuc => $arg ) {
		register_post_meta( 'dokument', $kljuc, $arg + [ 'single' => true, 'show_in_rest' => true,
			'auth_callback' => fn() => current_user_can( 'edit_posts' ) ] );
	}
} );

// Zadane vrste dokumenata (prema izborniku postojeće stranice).
add_action( 'init', function () {
	if ( wp_installing() || get_option( 'rea_vrste_postavljene' ) ) { return; }
	foreach ( [ 'Javna nabava', 'Stručni dokumenti', 'Službeni dokumenti', 'Pravo na pristup informacijama' ] as $v ) {
		if ( ! term_exists( $v, 'vrsta_dokumenta' ) ) { wp_insert_term( $v, 'vrsta_dokumenta' ); }
	}
	update_option( 'rea_vrste_postavljene', 1 );
}, 20 );

/* 2. Polylang: novi tipovi su prevodivi -------------------------------- */
add_filter( 'pll_get_post_types', fn( $t ) => $t + [ 'projekt' => 'projekt', 'dokument' => 'dokument' ] );
add_filter( 'pll_get_taxonomies', fn( $t ) => $t + [ 'vrsta_dokumenta' => 'vrsta_dokumenta' ] );

/* 3. Uređivačko iskustvo: urednici vide samo potrebne blokove ---------- */
add_filter( 'allowed_block_types_all', function ( $dopusteni, $kontekst ) {
	if ( current_user_can( 'manage_options' ) ) { return $dopusteni; } // administrator vidi sve
	return [
		'core/paragraph', 'core/heading', 'core/list', 'core/list-item', 'core/quote',
		'core/image', 'core/gallery', 'core/file', 'core/table', 'core/buttons', 'core/button',
		'core/embed', 'core/separator', 'core/details',
	];
}, 10, 2 );

/* 4. Schema.org (JSON-LD) – bez dodatka ------------------------------- */
add_action( 'wp_head', function () {
	$org = [
		'@type' => 'GovernmentOrganization', // [PROVJERITI] s A2: GovernmentOrganization ili Organization
		'@id'   => home_url( '/#organizacija' ),
		'name'  => 'Regionalna energetska agencija Sjever',
		'url'   => home_url( '/' ),
		'logo'  => get_theme_file_uri( 'assets/logo.svg' ),
		'email' => 'info@rea-sjever.hr',
		'address' => [ '@type' => 'PostalAddress', 'streetAddress' => 'Trg dr. Žarka Dolinara 1', 'postalCode' => '48000', 'addressLocality' => 'Koprivnica', 'addressCountry' => 'HR' ],
	];
	$graf = [ $org ];
	if ( is_singular( 'post' ) ) {
		$graf[] = [
			'@type'         => 'NewsArticle',
			'headline'      => wp_strip_all_tags( get_the_title() ),
			'datePublished' => get_the_date( 'c' ),
			'dateModified'  => get_the_modified_date( 'c' ),
			'inLanguage'    => function_exists( 'pll_current_language' ) ? pll_current_language( 'locale' ) : get_locale(),
			'publisher'     => [ '@id' => $org['@id'] ],
			'image'         => get_the_post_thumbnail_url( null, 'large' ) ?: null,
			'mainEntityOfPage' => get_permalink(),
		];
	}
	echo '<script type="application/ld+json">' . wp_json_encode( [ '@context' => 'https://schema.org', '@graph' => $graf ], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES ) . "</script>\n";
} );

/* 5. Manje nepotrebnog koda i površine napada ------------------------- */
remove_action( 'wp_head', 'print_emoji_detection_script', 7 );
remove_action( 'wp_print_styles', 'print_emoji_styles' );
remove_action( 'wp_head', 'wp_generator' );
add_filter( 'xmlrpc_enabled', '__return_false' );
// Javni popis korisnika preko REST-a (/wp/v2/users) zatvoren za neprijavljene.
add_filter( 'rest_endpoints', function ( $e ) {
	if ( ! is_user_logged_in() ) { unset( $e['/wp/v2/users'], $e['/wp/v2/users/(?P<id>[\d]+)'] ); }
	return $e;
} );

/* 6. Jezik i prijevodi u REST-u (Polylang besplatni ih ne izlaže) – potrebno za opciju C i za migraciju */
add_action( 'rest_api_init', function () {
	if ( ! function_exists( 'pll_get_post_language' ) ) { return; }
	foreach ( [ 'post', 'page', 'projekt', 'dokument' ] as $tip ) {
		register_rest_field( $tip, 'jezik', [ 'get_callback' => fn( $o ) => pll_get_post_language( $o['id'] ) ] );
		register_rest_field( $tip, 'prijevodi', [ 'get_callback' => fn( $o ) => (object) pll_get_post_translations( $o['id'] ) ] );
	}
} );
