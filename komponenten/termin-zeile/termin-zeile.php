<?php
/**
 * Termin-Zeile – Args: datum (Y-m-d), titel, meta (z. B. «14.00 Uhr · Restaurant»), kategorie, url
 * Quelle z. B. CPT «termin» mit ACF-Feld «datum».
 */
$a = wp_parse_args( $args ?? [], [ 'datum' => '', 'titel' => '', 'meta' => '', 'kategorie' => '', 'url' => '#' ] );
$ts = strtotime( $a['datum'] );
?>
<li class="ib-termin" data-ib-item>
  <div class="ib-termin__datum" aria-hidden="true">
    <span class="ib-kennzahl ib-termin__tag"><?php echo esc_html( date_i18n( 'j', $ts ) ); ?></span>
    <span class="ib-label ib-termin__monat"><?php echo esc_html( date_i18n( 'M', $ts ) ); ?></span>
  </div>
  <div class="ib-termin__inhalt">
    <?php if ( $a['kategorie'] ) : ?><span class="ib-tag"><?php echo esc_html( $a['kategorie'] ); ?></span><?php endif; ?>
    <h3 class="ib-h4"><?php echo esc_html( $a['titel'] ); ?></h3>
    <p class="ib-termin__meta"><time datetime="<?php echo esc_attr( $a['datum'] ); ?>"><?php echo esc_html( date_i18n( 'j. F Y', $ts ) ); ?></time> · <?php echo esc_html( $a['meta'] ); ?></p>
  </div>
  <a class="ib-btn ib-btn--sekundaer ib-btn--klein" href="<?php echo esc_url( $a['url'] ); ?>">Details<span class="ib-sr-only"> zu <?php echo esc_html( $a['titel'] ); ?></span></a>
</li>
