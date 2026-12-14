<?php
/**
 * Formular – Figma «Formular/…»
 * Empfehlung: Gravity Forms oder Contact Form 7 verwenden und deren Markup per Filter
 * auf diese Klassen mappen (.ib-feld, .ib-feld__label, .ib-feld__input, .ib-wahl, .ib-meldung).
 *
 * Beispiel Einzelfeld:
 * get_template_part( 'template-parts/komponenten/formular', null, [
 *   'id' => 'vorname', 'label' => 'Vorname', 'typ' => 'text', 'pflicht' => true, 'platzhalter' => 'Bitte eingeben',
 * ] );
 */
$a = wp_parse_args( $args ?? [], [ 'id' => '', 'label' => '', 'typ' => 'text', 'pflicht' => false, 'platzhalter' => '', 'optionen' => [], 'hilfe' => '' ] );
$req = $a['pflicht'] ? ' required' : '';
?>
<div class="ib-feld">
  <label class="ib-feld__label" for="<?php echo esc_attr( $a['id'] ); ?>"><?php echo esc_html( $a['label'] ); ?><?php if ( $a['pflicht'] ) : ?><span class="ib-pflicht" aria-hidden="true">*</span><?php endif; ?></label>
  <?php if ( $a['typ'] === 'textarea' ) : ?>
    <textarea class="ib-feld__input" id="<?php echo esc_attr( $a['id'] ); ?>" name="<?php echo esc_attr( $a['id'] ); ?>" placeholder="<?php echo esc_attr( $a['platzhalter'] ); ?>"<?php echo $req; ?>></textarea>
  <?php elseif ( $a['typ'] === 'select' ) : ?>
    <select class="ib-feld__input" id="<?php echo esc_attr( $a['id'] ); ?>" name="<?php echo esc_attr( $a['id'] ); ?>"<?php echo $req; ?>>
      <option value="">– Bitte auswählen –</option>
      <?php foreach ( $a['optionen'] as $o ) : ?><option><?php echo esc_html( $o ); ?></option><?php endforeach; ?>
    </select>
  <?php else : ?>
    <input class="ib-feld__input" type="<?php echo esc_attr( $a['typ'] ); ?>" id="<?php echo esc_attr( $a['id'] ); ?>" name="<?php echo esc_attr( $a['id'] ); ?>" placeholder="<?php echo esc_attr( $a['platzhalter'] ); ?>"<?php echo $req; ?>>
  <?php endif; ?>
  <p class="ib-feld__hilfe" hidden><?php echo esc_html( $a['hilfe'] ?: 'Bitte füllen Sie dieses Feld aus.' ); ?></p>
</div>
