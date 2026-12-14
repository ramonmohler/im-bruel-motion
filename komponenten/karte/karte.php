<?php
/**
 * Karte – Figma «Karte» (ein Bauteil, sechs Typen)
 *
 * get_template_part( 'template-parts/komponenten/karte', null, [
 *   'typ'     => 'bild',    // text | zitat | bild | merkmal | kostenteil | person
 *   'titel'   => 'Soziale Interaktionen',
 *   'text'    => '…',
 *   'link'    => '/alltag/', // leer = «Link anzeigen» aus → keine Hover-Bewegung
 *   'link_label' => 'Mehr erfahren',
 *   'bild'    => $attachment_id,
 *   'zusatz'  => '',         // Person: Erreichbarkeit · Zitat: Rolle · Kostenteil: Tag
 *   'email'   => '',         // Person, optional
 *   'telefon' => '',         // Person, optional
 * ] );
 */
$a = wp_parse_args( $args ?? [], [ 'typ' => 'text', 'titel' => '', 'text' => '', 'link' => '', 'link_label' => 'Mehr erfahren', 'bild' => 0, 'zusatz' => '', 'email' => '', 'telefon' => '' ] );
$t = $a['typ'];
$tag = $a['link'] && in_array( $t, [ 'text', 'bild', 'merkmal' ], true ) ? 'a' : 'div';
$attr = $tag === 'a' ? ' href="' . esc_url( $a['link'] ) . '" data-ib-hover' : '';

if ( $t === 'zitat' ) : ?>
  <figure class="ib-karte ib-karte--zitat" data-ib-item>
    <blockquote>«<?php echo esc_html( $a['text'] ); ?>»</blockquote>
    <figcaption><strong><?php echo esc_html( $a['titel'] ); ?></strong><?php if ( $a['zusatz'] ) : ?><small><?php echo esc_html( $a['zusatz'] ); ?></small><?php endif; ?></figcaption>
  </figure>
<?php elseif ( $t === 'person' ) : ?>
  <article class="ib-karte ib-karte--person" data-ib-item>
    <div class="ib-bild"><?php echo wp_get_attachment_image( $a['bild'], 'medium_large', false, [ 'loading' => 'lazy', 'alt' => '' ] ); ?></div>
    <div class="ib-karte__text-gruppe">
      <h3 class="ib-karte__name"><?php echo esc_html( $a['titel'] ); ?></h3>
      <p class="ib-karte__funktion"><?php echo esc_html( $a['text'] ); ?></p>
      <?php if ( $a['zusatz'] ) : ?><p class="ib-karte__zusatz"><?php echo esc_html( $a['zusatz'] ); ?></p><?php endif; ?>
    </div>
    <?php if ( $a['email'] || $a['telefon'] ) : ?>
      <div class="ib-karte__kontakt">
        <?php if ( $a['email'] ) get_template_part( 'template-parts/komponenten/kontakt-pille', null, [ 'typ' => 'mail', 'wert' => $a['email'] ] ); ?>
        <?php if ( $a['telefon'] ) get_template_part( 'template-parts/komponenten/kontakt-pille', null, [ 'typ' => 'telefon', 'wert' => $a['telefon'] ] ); ?>
      </div>
    <?php endif; ?>
  </article>
<?php else : ?>
  <<?php echo $tag; ?> class="ib-karte ib-karte--<?php echo esc_attr( $t ); ?>"<?php echo $attr; ?> data-ib-item>
    <?php if ( $t === 'bild' ) : ?><span class="ib-karte__foto"><?php echo wp_get_attachment_image( $a['bild'], 'large', false, [ 'loading' => 'lazy', 'alt' => '', 'data-ib-hover-bild' => '' ] ); ?></span><?php endif; ?>
    <?php if ( $t === 'kostenteil' && $a['zusatz'] ) : ?><span class="ib-tag"><?php echo esc_html( $a['zusatz'] ); ?></span><?php endif; ?>
    <h3 class="ib-karte__titel"><?php echo esc_html( $a['titel'] ); ?></h3>
    <?php if ( $a['text'] ) : ?><p class="ib-karte__text"><?php echo esc_html( $a['text'] ); ?></p><?php endif; ?>
    <?php if ( $tag === 'a' ) : ?><span class="ib-karte__link"><?php echo esc_html( $a['link_label'] ); ?> <span data-ib-hover-pfeil>→</span></span><?php endif; ?>
  </<?php echo $tag; ?>>
<?php endif;
