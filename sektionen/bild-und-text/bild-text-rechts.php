<?php
/**
 * Sektion «Bild und Text – Bild rechts»
 * Figma: Desktop 275:6015 · Mobile 275:6039 · Wide 294:9704
 *
 * get_template_part( 'template-parts/sektionen/bild-text-rechts', null, [
 *   'bild'         => 123,                        // Attachment-ID
 *   'tag'          => 'Villa Theresa',
 *   'titel'        => "Demenz-Heimat\nVilla Theresa.",   // \n = Zeilenumbruch (nur Desktop)
 *   'text'         => '…',
 *   'punkte'       => [ 'Geschützter Garten zum Verweilen', '…' ],  // Aufzählung, optional
 *   'button_label' => 'Villa Theresa kennenlernen',
 *   'button_url'   => '/…/',
 *   'flaeche'      => 'creme',     // creme | creme-warm
 * ] );
 *
 * Benötigt: bild-text-rechts.css, komponenten/tag, komponenten/button, komponenten/aufzaehlung (CSS).
 */
$a = wp_parse_args( $args ?? [], [
	'bild'         => 0,
	'tag'          => '',
	'titel'        => '',
	'text'         => '',
	'punkte'       => [],
	'button_label' => '',
	'button_url'   => '',
	'flaeche'      => 'creme',
] );
$titel = implode( ' <br>', array_map( 'esc_html', explode( "\n", $a['titel'] ) ) );
?>
<section class="ib-sektion ib-s-btr" data-flaeche="<?php echo esc_attr( $a['flaeche'] ); ?>">
  <div class="ib-s-btr__inhalt">
    <div class="ib-bild ib-s-btr__bild" data-ib-reveal="rechts">
      <?php echo wp_get_attachment_image( $a['bild'], 'large', false, [ 'loading' => 'lazy', 'sizes' => '(min-width: 1024px) 50vw, 100vw', 'data-ib-parallax' => '' ] ); ?>
    </div>
    <div class="ib-s-btr__text" data-ib-stagger>
    <?php if ( $a['tag'] ) : ?><div data-ib-item><?php get_template_part( 'template-parts/komponenten/tag', null, [ 'text' => $a['tag'] ] ); ?></div><?php endif; ?>
    <h2 class="ib-h2 ib-s-btr__titel" data-ib-split><?php echo $titel; // bereits escaped ?></h2>
    <?php if ( $a['text'] ) : ?><p class="ib-body" data-ib-item><?php echo wp_kses_post( $a['text'] ); ?></p><?php endif; ?>
    <?php if ( $a['punkte'] ) : ?>
      <?php /* Markup der Komponente «Aufzählung» (.ib-liste), aber ohne eigenes data-ib-stagger:
               die Punkte laufen in der Staffel der Textspalte mit. */ ?>
      <ul class="ib-liste" role="list">
        <?php foreach ( $a['punkte'] as $p ) : ?><li data-ib-item><?php echo wp_kses_post( $p ); ?></li><?php endforeach; ?>
      </ul>
    <?php endif; ?>
    <?php if ( $a['button_label'] ) : ?>
      <div data-ib-item><?php get_template_part( 'template-parts/komponenten/button', null, [ 'label' => $a['button_label'], 'url' => $a['button_url'] ] ); ?></div>
    <?php endif; ?>
    </div>
  </div>
</section>
