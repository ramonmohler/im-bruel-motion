<?php
/**
 * Tabs – Args: id (eindeutig), label (aria-label der Liste),
 *              tabs => [ [ 'titel' => 'Alle', 'inhalt' => callable|string ], … ]
 * Elemente im Panel mit data-ib-item auszeichnen, damit sie beim Wechsel gestaffelt erscheinen.
 */
$a = wp_parse_args( $args ?? [], [ 'id' => 'tabs', 'label' => '', 'tabs' => [] ] );
?>
<div class="ib-stack ib-stack--block" data-ib-tabs>
  <div class="ib-tabs__liste" role="tablist" aria-label="<?php echo esc_attr( $a['label'] ); ?>">
    <span class="ib-tabs__indikator" data-ib-tab-indikator aria-hidden="true"></span>
    <?php foreach ( $a['tabs'] as $i => $t ) : ?>
      <button class="ib-tabs__tab" role="tab" id="<?php echo esc_attr( "{$a['id']}-t{$i}" ); ?>" aria-controls="<?php echo esc_attr( "{$a['id']}-p{$i}" ); ?>" aria-selected="<?php echo $i === 0 ? 'true' : 'false'; ?>"<?php echo $i ? ' tabindex="-1"' : ''; ?>><?php echo esc_html( $t['titel'] ); ?></button>
    <?php endforeach; ?>
  </div>
  <?php foreach ( $a['tabs'] as $i => $t ) : ?>
    <div role="tabpanel" id="<?php echo esc_attr( "{$a['id']}-p{$i}" ); ?>" aria-labelledby="<?php echo esc_attr( "{$a['id']}-t{$i}" ); ?>"<?php echo $i ? ' hidden' : ''; ?>>
      <?php is_callable( $t['inhalt'] ) ? call_user_func( $t['inhalt'] ) : print( wp_kses_post( $t['inhalt'] ) ); ?>
    </div>
  <?php endforeach; ?>
</div>
