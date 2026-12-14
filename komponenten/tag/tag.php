<?php
/** Tag – Args: text, ton (hell|invers|highlight) */
$a = wp_parse_args( $args ?? [], [ 'text' => '', 'ton' => 'hell' ] );
?>
<span class="ib-tag<?php echo $a['ton'] !== 'hell' ? ' ib-tag--' . esc_attr( $a['ton'] ) : ''; ?>"><?php echo esc_html( $a['text'] ); ?></span>
