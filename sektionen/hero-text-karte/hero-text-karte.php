<?php
/**
 * Sektion «Hero – Text links, Karte rechts»
 * Figma: Desktop 278:8956 · Mobile 278:8987 · Wide 294:9912
 *
 * get_template_part( 'template-parts/sektionen/hero-text-karte', null, [
 *   'bild'         => 123,                          // Attachment-ID
 *   'titel'        => "Das Alterszentrum\nmitten in Aesch.", // \n = Zeilenumbruch
 *   'button_label' => 'Passendes Angebot finden',
 *   'button_url'   => '/angebot/',
 *   'karte'        => [                              // leer/false = keine Karte
 *     'titel'  => '3 Zimmer',
 *     'akzent' => 'frei',                           // grün hervorgehoben
 *     'text'   => 'Entlastungszimmer für einige Tage oder Wochen – jetzt anfragen.',
 *     'stand'  => 'Stand heute',
 *     'url'    => '',                               // optional: ganze Karte verlinkt
 *   ],
 * ] );
 *
 * Benötigt: hero-text-karte.css, hero-text-karte.js, komponenten/button.
 * Die Karte erscheint nur ab 1024 px (wie in Figma: Mobile ohne Karte).
 */
$a = wp_parse_args( $args ?? [], [
	'bild'         => 0,
	'titel'        => '',
	'button_label' => '',
	'button_url'   => '',
	'karte'        => [],
] );
$k = $a['karte'] ? wp_parse_args( $a['karte'], [ 'titel' => '', 'akzent' => '', 'text' => '', 'stand' => '', 'url' => '' ] ) : null;
?>
<section class="ib-sektion ib-s-hero" data-flaeche="creme">
  <div class="ib-s-hero__buehne">
    <div class="ib-s-hero__bild">
      <?php echo wp_get_attachment_image( $a['bild'], 'full', false, [ 'loading' => 'eager', 'fetchpriority' => 'high', 'sizes' => '100vw' ] ); ?>
    </div>
    <div class="ib-s-hero__ebene">
      <div class="ib-s-hero__text">
        <h1 class="ib-display ib-s-hero__titel" data-ib-split="sofort"><?php echo nl2br( esc_html( $a['titel'] ) ); ?></h1>
        <?php if ( $a['button_label'] ) : ?>
          <div class="ib-s-hero__aktion">
            <?php get_template_part( 'template-parts/komponenten/button', null, [ 'label' => $a['button_label'], 'url' => $a['button_url'] ] ); ?>
          </div>
        <?php endif; ?>
      </div>
      <?php if ( $k ) :
        $tag = $k['url'] ? 'a' : 'div'; ?>
        <<?php echo $tag; ?> class="ib-s-hero__karte"<?php echo $k['url'] ? ' href="' . esc_url( $k['url'] ) . '"' : ''; ?>>
          <p class="ib-s-hero__karte-titel"><?php echo esc_html( $k['titel'] ); ?><?php if ( $k['akzent'] ) : ?> <em><?php echo esc_html( $k['akzent'] ); ?></em><?php endif; ?></p>
          <?php if ( $k['text'] ) : ?><p class="ib-s-hero__karte-text"><?php echo esc_html( $k['text'] ); ?></p><?php endif; ?>
          <?php if ( $k['stand'] ) : ?><p class="ib-s-hero__stand"><?php echo esc_html( $k['stand'] ); ?></p><?php endif; ?>
        </<?php echo $tag; ?>>
      <?php endif; ?>
    </div>
  </div>
</section>
