<?php
define( 'DB_NAME', 'rea' ); define( 'DB_USER', '' ); define( 'DB_PASSWORD', '' ); define( 'DB_HOST', '' );
define( 'DB_CHARSET', 'utf8mb4' ); define( 'DB_COLLATE', '' );
define( 'DB_DIR', __DIR__ . '/wp-content/database/' ); define( 'DB_FILE', 'rea.sqlite' );
define("AUTH_KEY", "49b84f2c1442655b0c9b1f511814640655d68c279df5c928499b57bf2f97095e");
define("SECURE_AUTH_KEY", "58e1d84f7c4ace1a7f2b9e972bc98ab49112101ef9fed8c7a539c5127b22b900");
define("LOGGED_IN_KEY", "3bc3c3c321342c4326149d56593b2964a831f96c55baabbd9745883ce026f784");
define("NONCE_KEY", "a36497a241df76dccea327c551161bf49ce42014bf7aa7712196ef740cdd7561");
define("AUTH_SALT", "0e2835282a26dc7184e3a5dcd40e6fabd23f4b3d678377e6accfec0ee9be1516");
define("SECURE_AUTH_SALT", "4f438d0c60cac88ee9d322aa397134e31e08aa6368c65baf10f0a5fd7fbb645d");
define("LOGGED_IN_SALT", "c140ec4f661586011a2599004e6ae92fd9c83b23fa80a321ab2881129e078a63");
define("NONCE_SALT", "5e9340cba85c3a0edc2d8c407eac17af18dc0f268de59af1e2886a41cd1f1fc5");
$table_prefix = 'wp_';
define( 'WP_HOME', 'http://localhost:8881' ); define( 'WP_SITEURL', 'http://localhost:8881' );
define( 'WP_DEBUG', true ); define( 'WP_DEBUG_LOG', true ); define( 'WP_DEBUG_DISPLAY', false );
define( 'DISALLOW_FILE_EDIT', true );        // nema uređivanja koda iz administracije
define( 'AUTOMATIC_UPDATER_DISABLED', true ); // spike: bez mreže prema api.wordpress.org iz pozadine
define( 'WP_ENVIRONMENT_TYPE', 'local' );
if ( ! defined( 'ABSPATH' ) ) { define( 'ABSPATH', __DIR__ . '/' ); }
require_once ABSPATH . 'wp-settings.php';
