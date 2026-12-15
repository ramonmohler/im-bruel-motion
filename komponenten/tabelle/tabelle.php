<?php
/**
 * Tabelle (Preistabelle)
 * Args: kopf => [ 'Position', 'CHF' ], zeilen => [ [ 'titel' => '', 'beschreibung' => '', 'betrag' => '400.00' ], … ], fuss => ''
 * Quelle z. B. ACF-Repeater «preise».
 */
$a = wp_parse_args( $args ?? [], [ 'kopf' => [ 'Position', 'CHF' ], 'zeilen' => [], 'fuss' => '', 'label' => '' ] );
?>
<div class="ib-tabelle" data-ib-reveal>
  <div class="ib-tabelle__kopf" aria-hidden="true"><span><?php echo esc_html( $a['kopf'][0] ); ?></span><span><?php echo esc_html( $a['kopf'][1] ); ?></span></div>
  <ul class="ib-listenzeilen" role="list" data-ib-stagger<?php echo $a['label'] ? ' aria-label="' . esc_attr( $a['label'] ) . '"' : ''; ?>>
    <?php foreach ( $a['zeilen'] as $z ) :
      get_template_part( 'template-parts/komponenten/listenzeile', null, [ 'typ' => 'preis', 'titel' => $z['titel'], 'beschreibung' => $z['beschreibung'] ?? '', 'betrag' => $z['betrag'] ] );
    endforeach; ?>
  </ul>
  <?php if ( $a['fuss'] ) : ?><p class="ib-tabelle__fuss"><?php echo esc_html( $a['fuss'] ); ?></p><?php endif; ?>
</div>
