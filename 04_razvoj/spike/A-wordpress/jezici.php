<?php
// Postavlja jezike u Polylangu (hr zadani, en) bez sučelja.
if ( PHP_SAPI !== 'cli' ) { exit; }
$_SERVER['HTTP_HOST'] = 'localhost:8881'; $_SERVER['REQUEST_URI'] = '/';
define( 'WP_ADMIN', true );
require __DIR__ . '/wp/wp-load.php';
require_once ABSPATH . 'wp-admin/includes/admin.php';
if ( ! function_exists( 'PLL' ) ) { exit( "Polylang nije aktivan\n" ); }
$model = PLL()->model;
echo 'Model: ' . get_class( $model ) . "\n";
$postojeci = wp_list_pluck( $model->get_languages_list(), 'slug' );
foreach ( [
	[ 'name' => 'Hrvatski', 'slug' => 'hr', 'locale' => 'hr', 'rtl' => false, 'term_group' => 0, 'flag' => 'hr' ],
	[ 'name' => 'English',  'slug' => 'en', 'locale' => 'en_GB', 'rtl' => false, 'term_group' => 1, 'flag' => 'gb' ],
] as $jezik ) {
	if ( in_array( $jezik['slug'], $postojeci, true ) ) { continue; }
	$r = method_exists( $model, 'add_language' ) ? $model->add_language( $jezik ) : ( isset( $model->languages ) ? $model->languages->add( $jezik ) : new WP_Error( 'x', 'nema API-ja' ) );
	echo $jezik['slug'] . ': ' . ( is_wp_error( $r ) ? $r->get_error_message() : 'dodan' ) . "\n";
}
// URL: jezik iz putanje, zadani jezik bez prefiksa (kao na postojećoj stranici: / i /en/).
$o = (array) get_option( 'polylang', [] ); $o['force_lang'] = 1; $o['hide_default'] = 1; $o['rewrite'] = 1; $o['default_lang'] = 'hr';
update_option( 'polylang', $o );
delete_option( 'rewrite_rules' ); // pravila se regeneriraju pri prvom zahtjevu (Polylang dodaje svoja samo u web kontekstu)
echo "Jezici: " . implode( ', ', wp_list_pluck( PLL()->model->get_languages_list(), 'slug' ) ) . "\n";
