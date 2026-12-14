<?php
/** Kontakt-Pille – Args: typ (mail|telefon), wert (Adresse/Nummer), label (optional), ton (hell|weiss) */
$a = wp_parse_args( $args ?? [], [ 'typ' => 'mail', 'wert' => '', 'label' => '', 'ton' => 'hell' ] );
$href  = $a['typ'] === 'mail' ? 'mailto:' . antispambot( $a['wert'] ) : 'tel:' . preg_replace( '/[^+\d]/', '', $a['wert'] );
$label = $a['label'] ?: ( $a['typ'] === 'mail' ? 'E-Mail' : $a['wert'] );
?>
<a class="ib-pille<?php echo $a['ton'] === 'weiss' ? ' ib-pille--weiss' : ''; ?>" href="<?php echo esc_attr( $href ); ?>">
  <?php ib_icon( $a['typ'] === 'mail' ? 'mail' : 'telefon' ); ?><span><?php echo esc_html( $label ); ?></span>
</a>
