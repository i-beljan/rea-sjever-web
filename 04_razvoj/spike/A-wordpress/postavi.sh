#!/usr/bin/env bash
# Ponovljivo postavljanje spikea A (WordPress blok-tema + SQLite + Polylang), bez Dockera i bez MySQL-a.
# Preuzima samo sa službenih izvora: downloads.wordpress.org.
set -euo pipefail
cd "$(dirname "$0")"
WP_VER=7.2; SQLITE_VER=3.2.1; PLL_VER=3.9.3
mkdir -p _preuzeto
[ -f _preuzeto/wordpress.zip ] || curl -sSfL -o _preuzeto/wordpress.zip "https://downloads.wordpress.org/release/wordpress-$WP_VER.zip"
[ -f _preuzeto/sqlite.zip ]    || curl -sSfL -o _preuzeto/sqlite.zip "https://downloads.wordpress.org/plugin/sqlite-database-integration.$SQLITE_VER.zip"
[ -f _preuzeto/polylang.zip ]  || curl -sSfL -o _preuzeto/polylang.zip "https://downloads.wordpress.org/plugin/polylang.$PLL_VER.zip"
if [ ! -d wp ]; then
  unzip -q _preuzeto/wordpress.zip -d . && mv wordpress wp
  unzip -q _preuzeto/sqlite.zip -d wp/wp-content/plugins
  unzip -q _preuzeto/polylang.zip -d wp/wp-content/plugins
fi
P="$PWD/wp/wp-content/plugins/sqlite-database-integration"
sed -e "s#{SQLITE_IMPLEMENTATION_FOLDER_PATH}#$P#" -e "s#{SQLITE_PLUGIN}#sqlite-database-integration/load.php#" "$P/db.copy" > wp/wp-content/db.php
rm -rf wp/wp-content/themes/rea-sjever wp/wp-content/mu-plugins
cp -r tema/rea-sjever wp/wp-content/themes/rea-sjever
mkdir -p wp/wp-content/mu-plugins && cp mu-plugins/*.php wp/wp-content/mu-plugins/
if [ ! -f wp/wp-config.php ]; then
  SALT=$(php -r 'foreach(["AUTH_KEY","SECURE_AUTH_KEY","LOGGED_IN_KEY","NONCE_KEY","AUTH_SALT","SECURE_AUTH_SALT","LOGGED_IN_SALT","NONCE_SALT"] as $k) echo "define(\"$k\", \"".bin2hex(random_bytes(32))."\");\n";')
  cat > wp/wp-config.php <<CFG
<?php
define( 'DB_NAME', 'rea' ); define( 'DB_USER', '' ); define( 'DB_PASSWORD', '' ); define( 'DB_HOST', '' );
define( 'DB_CHARSET', 'utf8mb4' ); define( 'DB_COLLATE', '' );
define( 'DB_DIR', __DIR__ . '/wp-content/database/' ); define( 'DB_FILE', 'rea.sqlite' );
$SALT
\$table_prefix = 'wp_';
define( 'WP_HOME', 'http://localhost:8881' ); define( 'WP_SITEURL', 'http://localhost:8881' );
define( 'WP_DEBUG', true ); define( 'WP_DEBUG_LOG', true ); define( 'WP_DEBUG_DISPLAY', false );
define( 'DISALLOW_FILE_EDIT', true );        // nema uređivanja koda iz administracije
define( 'AUTOMATIC_UPDATER_DISABLED', true ); // spike: bez mreže prema api.wordpress.org iz pozadine
define( 'WP_ENVIRONMENT_TYPE', 'local' );
if ( ! defined( 'ABSPATH' ) ) { define( 'ABSPATH', __DIR__ . '/' ); }
require_once ABSPATH . 'wp-settings.php';
CFG
fi
php instaliraj.php
php jezici.php
php uvoz.php --slike
php dokument-primjer.php
php jezik-sucelja.php || echo "Paket prijevoda nije dohvaćen (mreža) – sučelje ostaje na engleskom."
echo "Pokreni: PHP_CLI_SERVER_WORKERS=4 php -S localhost:8881 -t wp router.php   (administracija: /wp-admin, korisnik urednik-admin, lozinka u wp/.lozinka-admin)"
