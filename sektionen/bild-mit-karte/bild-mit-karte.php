<?php
/**
 * Sektion «Bild mit Karte» (Variante Karte = Links | Rechts)
 * Figma: Desktop 294:9698 (Links 275:5628 · Rechts 294:9678) · Mobile 275:5655 · Wide 294:10294
 *
 * get_template_part( 'template-parts/sektionen/bild-mit-karte', null, [
 *   'bild'         => 123,                          // Attachment-ID
 *   'karte'        => 'links',                      // links | rechts
 *   'tag'          => 'Finanzierung & Unterstützung',
 *   'titel'        => "Wenn das Geld\nnicht reicht.", // \n = Zeilenumbruch (nur Desktop)
 *   'text'         => 'Reichen Rente und Vermögen nicht aus, …',
 *   'punkte'       => [                             // Figma «Punkt-Text 2 anzeigen» = 'text' leer lassen
 *     [ 'titel' => 'Ergänzungsleistungen (EL)', 'text' => 'Bis CHF 160.– pro Tag, …' ],
 *   ],
 *   'button_label' => 'Beratung vereinbaren',
 *   'button_url'   => '/kontakt/',
 *   'flaeche'      => 'creme',                       // creme | creme-warm
 * ] );
 *
 * Benötigt: bild-mit-karte.css, komponenten/tag, komponenten/button.
 */
$a = wp_parse_args( $args ?? [], [
	'bild'         => 0,
	'karte'        => 'links',
	'tag'          => '',
	'titel'        => '',
	'text'         => '',
	'punkte'       => [],
	'button_label' => '',
	'button_url'   => '',
	'flaeche'      => 'creme',
] );
$rechts = $a['karte'] === 'rechts';
$titel  = implode( ' <br>', array_map( 'esc_html', explode( "\n", $a['titel'] ) ) );
?>
<section class="ib-sektion ib-s-bmk<?php echo $rechts ? ' ib-s-bmk--rechts' : ''; ?>" data-flaeche="<?php echo esc_attr( $a['flaeche'] ); ?>">
  <div class="ib-s-bmk__rahmen">
    <div class="ib-bild">
      <?php echo wp_get_attachment_image( $a['bild'], 'full', false, [ 'loading' => 'lazy', 'sizes' => '100vw', 'data-ib-parallax' => '' ] ); ?>
    </div>
    <div class="ib-s-bmk__karte" data-ib-reveal="<?php echo $rechts ? 'rechts' : 'links'; ?>" data-ib-stagger>
      <?php if ( $a['tag'] ) : ?><div data-ib-item><?php get_template_part( 'template-parts/komponenten/tag', null, [ 'text' => $a['tag'] ] ); ?></div><?php endif; ?>
      <h2 class="ib-h2 ib-s-bmk__titel" data-ib-split><?php echo $titel; // bereits escaped ?></h2>
      <?php if ( $a['text'] ) : ?><p class="ib-body" data-ib-item><?php echo wp_kses_post( $a['text'] ); ?></p><?php endif; ?>
      <?php if ( $a['punkte'] ) : ?>
        <ul class="ib-s-bmk__punkte" role="list">
          <?php foreach ( $a['punkte'] as $p ) : $p = wp_parse_args( $p, [ 'titel' => '', 'text' => '' ] ); ?>
            <li class="ib-s-bmk__punkt" data-ib-item>
              <strong class="ib-s-bmk__punkt-titel"><?php echo esc_html( $p['titel'] ); ?></strong>
              <?php if ( $p['text'] ) : ?><span class="ib-s-bmk__punkt-text"><?php echo esc_html( $p['text'] ); ?></span><?php endif; ?>
            </li>
          <?php endforeach; ?>
        </ul>
      <?php endif; ?>
      <?php if ( $a['button_label'] ) : ?>
        <div data-ib-item><?php get_template_part( 'template-parts/komponenten/button', null, [ 'label' => $a['button_label'], 'url' => $a['button_url'] ] ); ?></div>
      <?php endif; ?>
    </div>
  </div>
</section>
