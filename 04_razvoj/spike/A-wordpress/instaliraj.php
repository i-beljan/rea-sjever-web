<?php
// Instalacija WordPressa bez WP-CLI-ja: koristi WordPressov vlastiti instalacijski API.
// Pokretanje: php instaliraj.php (iz mape A-wordpress), nakon postavi.sh.
if ( PHP_SAPI !== 'cli' ) { exit; }
define( 'WP_INSTALLING', true );
$_SERVER['HTTP_HOST'] = 'localhost:8881';
$_SERVER['REQUEST_URI'] = '/';
require __DIR__ . '/wp/wp-load.php';
require_once ABSPATH . 'wp-admin/includes/upgrade.php';
require_once ABSPATH . 'wp-admin/includes/plugin.php';

if ( ! is_blog_installed() ) {
	$lozinka = getenv( 'REA_SPIKE_LOZINKA' ) ?: wp_generate_password( 20 );
	wp_install( 'REA Sjever – spike', 'urednik-admin', 'spike@example.test', false, '', $lozinka, 'hr' );
	file_put_contents( __DIR__ . '/wp/.lozinka-admin', $lozinka . "\n" ); // samo lokalno, u .gitignore
	echo "Instalirano.\n";
}
update_option( 'permalink_structure', '/%category%/%postname%/' ); // kao postojeća stranica: /vijesti/slug/, /en/news/slug/
update_option( 'blog_public', 0 ); // spike se ne indeksira
switch_theme( 'rea-sjever' );
foreach ( [ 'sqlite-database-integration/load.php', 'polylang/polylang.php' ] as $p ) {
	$r = activate_plugin( $p, '', false, true );
	echo $p . ': ' . ( is_wp_error( $r ) ? $r->get_error_message() : 'aktivno' ) . "\n";
}
// Urednik (ne-administrator) za provjeru ograničenja blokova.
if ( ! username_exists( 'urednica' ) ) {
	wp_insert_user( [ 'user_login' => 'urednica', 'user_pass' => wp_generate_password( 20 ), 'role' => 'editor', 'user_email' => 'urednica@example.test' ] );
}
wp_delete_post( 1, true ); // zadana "Hello world" objava
delete_option( 'rewrite_rules' ); // pravila se regeneriraju pri prvom zahtjevu (Polylang dodaje svoja samo u web kontekstu)
echo "Gotovo.\n";
