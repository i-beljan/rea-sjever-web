<?php
define( 'DB_NAME', 'rea' ); define( 'DB_USER', '' ); define( 'DB_PASSWORD', '' ); define( 'DB_HOST', '' );
define( 'DB_CHARSET', 'utf8mb4' ); define( 'DB_COLLATE', '' );
define( 'DB_DIR', __DIR__ . '/wp-content/database/' ); define( 'DB_FILE', 'rea.sqlite' );
define("AUTH_KEY", "15fcd7fd089f3728dbc69dad9dfa442a0e789601f7735a0486b6e46a6678465e");
define("SECURE_AUTH_KEY", "46066d30beccfc18f7b6921ca91d1de8ad3438f1ef7a32711d7fcbc067f0c67c");
define("LOGGED_IN_KEY", "c161599bb6f019b4a8cc756130f823f461872534d5e01d082e0ec385d4f36035");
define("NONCE_KEY", "1157167412f3e711b2e7420250bd0ad8cc5112ad698935d05bf8246aa0cbf758");
define("AUTH_SALT", "453440b34eae2e9265b0889d766fa2add2e660dfc94bccc5e4070a3af0f2f8be");
define("SECURE_AUTH_SALT", "51c924c697c85c2412742517de7a2d9954036fb73e88888e18b855b66d2eff91");
define("LOGGED_IN_SALT", "ebdc87d0300f05109b5646933ca72ef5e24d68d67f23094ac78c92fa5a921621");
define("NONCE_SALT", "e3f6831f674b6b4f847b567b152a0a9718fd3984fccec1affe1e1c89ecbdd6d0");
$table_prefix = 'wp_';
define( 'WP_HOME', 'http://localhost:8881' ); define( 'WP_SITEURL', 'http://localhost:8881' );
define( 'WP_DEBUG', true ); define( 'WP_DEBUG_LOG', true ); define( 'WP_DEBUG_DISPLAY', false );
define( 'DISALLOW_FILE_EDIT', true );        // nema uređivanja koda iz administracije
define( 'AUTOMATIC_UPDATER_DISABLED', true ); // spike: bez mreže prema api.wordpress.org iz pozadine
define( 'WP_ENVIRONMENT_TYPE', 'local' );
if ( ! defined( 'ABSPATH' ) ) { define( 'ABSPATH', __DIR__ . '/' ); }
require_once ABSPATH . 'wp-settings.php';
