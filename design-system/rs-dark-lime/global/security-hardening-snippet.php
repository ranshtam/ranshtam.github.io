/* RS security hardening: block XML-RPC completely, hide the PHP version header. */
if ( defined( 'XMLRPC_REQUEST' ) && XMLRPC_REQUEST ) {
	status_header( 403 );
	header( 'Content-Type: text/plain; charset=utf-8' );
	echo 'XML-RPC is disabled on this site.';
	exit;
}
add_filter( 'xmlrpc_enabled', '__return_false' );
add_filter( 'wp_headers', function ( $headers ) {
	unset( $headers['X-Pingback'] );
	return $headers;
} );
remove_action( 'wp_head', 'rsd_link' );
if ( function_exists( 'header_remove' ) && ! headers_sent() ) {
	header_remove( 'X-Powered-By' );
}
add_action( 'send_headers', function () {
	if ( ! headers_sent() ) {
		header_remove( 'X-Powered-By' );
	}
}, 99 );
add_action( 'login_init', function () {
	if ( ! headers_sent() ) {
		header_remove( 'X-Powered-By' );
	}
}, 0 );
