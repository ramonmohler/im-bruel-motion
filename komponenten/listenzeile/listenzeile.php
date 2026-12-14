<?php
/**
 * Listenzeile – Figma «Listenzeile»
 * Args: typ (download|link|preis), titel, beschreibung, url, betrag (bei preis), flaeche (seite|abgesetzt)
 * Für Download: 'url' = wp_get_attachment_url( $id ), Dateityp automatisch.
 */
$a = wp_parse_args( $args ?? [], [ 'typ' => 'link', 'titel' => '', 'beschreibung' => '', 'url' => '#', 'betrag' => '', 'flaeche' => 'seite' ] );
$fl = $a['flaeche'] === 'abgesetzt' ? ' ib-zeile--abgesetzt' : '';
?>
<li data-ib-item>
<?php if ( $a['typ'] === 'preis' ) : ?>
  <div class="ib-zeile ib-zeile--ohne">
    <span class="ib-zeile__text"><span class="ib-zeile__titel"><?php echo esc_html( $a['titel'] ); ?></span><span class="ib-zeile__beschreibung"><?php echo esc_html( $a['beschreibung'] ); ?></span></span>
    <span class="ib-zeile__betrag"><?php echo esc_html( $a['betrag'] ); ?></span>
  </div>
<?php else : $dl = $a['typ'] === 'download'; ?>
  <a class="ib-zeile ib-zeile--<?php echo esc_attr( $a['typ'] . $fl ); ?>" href="<?php echo esc_url( $a['url'] ); ?>"<?php echo $dl ? ' download' : ''; ?>>
    <span class="ib-zeile__text"><span class="ib-zeile__titel"><?php echo esc_html( $a['titel'] ); ?></span><span class="ib-zeile__beschreibung"><?php echo esc_html( $a['beschreibung'] ); ?></span></span>
    <span class="ib-zeile__aktion">
      <?php if ( $dl ) : ?><span class="ib-tag"><?php echo esc_html( strtoupper( pathinfo( $a['url'], PATHINFO_EXTENSION ) ?: 'PDF' ) ); ?></span><?php endif; ?>
      <span class="ib-iconbtn"<?php echo $dl ? ' data-richtung="runter"' : ''; ?>><?php ib_icon( $dl ? 'pfeil-runter' : 'pfeil-rechts' ); ?></span>
    </span>
  </a>
<?php endif; ?>
</li>
