<?php
/**
 * Akkordeon – Figma «Akkordeon»
 * Args: id, eintraege => [ [ 'frage' => '', 'antwort' => '' (HTML) ], … ],
 *       offen (Index, Standard 0; -1 = alle zu), mehrere (bool)
 * Tipp: Fragen aus ACF-Repeater oder einem FAQ-CPT laden.
 */
$a = wp_parse_args( $args ?? [], [ 'id' => 'faq', 'eintraege' => [], 'offen' => 0, 'mehrere' => false ] );
?>
<div class="ib-akkordeon-liste" data-ib-akkordeon<?php echo $a['mehrere'] ? '="mehrere"' : ''; ?>>
  <?php foreach ( $a['eintraege'] as $i => $e ) : $auf = $i === $a['offen']; $pid = "{$a['id']}-{$i}"; ?>
    <div class="ib-akkordeon<?php echo $auf ? ' is-offen' : ''; ?>">
      <h3><button class="ib-akkordeon__kopf" type="button" aria-expanded="<?php echo $auf ? 'true' : 'false'; ?>" aria-controls="<?php echo esc_attr( $pid ); ?>">
        <span><?php echo esc_html( $e['frage'] ); ?></span>
        <span class="ib-iconbtn" aria-hidden="true"><?php ib_icon( 'plus', 'ib-icon ib-icon--plus' ); ib_icon( 'minus', 'ib-icon ib-icon--minus' ); ?></span>
      </button></h3>
      <div class="ib-akkordeon__panel" id="<?php echo esc_attr( $pid ); ?>"><div class="ib-akkordeon__antwort"><?php echo wp_kses_post( wpautop( $e['antwort'] ) ); ?></div></div>
    </div>
  <?php endforeach; ?>
</div>
