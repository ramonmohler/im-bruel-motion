<?php
/**
 * Sektionskopf – Figma «Sektionskopf»
 * Args: typ (sektion|seitentitel), tag, titel, text, zentriert (bool), breadcrumb (bool – nutzt Yoast/RankMath, falls vorhanden)
 */
$a = wp_parse_args( $args ?? [], [ 'typ' => 'sektion', 'tag' => '', 'titel' => '', 'text' => '', 'zentriert' => true, 'breadcrumb' => false ] );
$seite = $a['typ'] === 'seitentitel';
?>
<header class="ib-kopf<?php echo $a['zentriert'] ? ' ib-kopf--zentriert' : ''; ?>" data-ib-stagger>
  <?php if ( $seite && $a['breadcrumb'] && function_exists( 'yoast_breadcrumb' ) ) : ?>
    <div class="ib-kopf__breadcrumb" data-ib-item><?php yoast_breadcrumb(); ?></div>
  <?php elseif ( $a['tag'] ) : ?>
    <span class="ib-tag" data-ib-item><?php echo esc_html( $a['tag'] ); ?></span>
  <?php endif; ?>
  <?php if ( $seite ) : ?>
    <h1 class="ib-display ib-kopf__titel" data-ib-split="sofort"><?php echo esc_html( $a['titel'] ); ?></h1>
  <?php else : ?>
    <h2 class="ib-h2 ib-kopf__titel" data-ib-split><?php echo esc_html( $a['titel'] ); ?></h2>
  <?php endif; ?>
  <?php if ( $a['text'] ) : ?><p class="ib-body ib-kopf__text" data-ib-item><?php echo wp_kses_post( $a['text'] ); ?></p><?php endif; ?>
</header>
