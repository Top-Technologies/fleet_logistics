def migrate(cr, version):
    """Preserve the displayed vehicle name when Orders stop linking to Fleet vehicles."""
    cr.execute("SELECT to_regclass('wb_logistics_order')")
    if not cr.fetchone()[0]:
        return

    cr.execute("ALTER TABLE wb_logistics_order ADD COLUMN IF NOT EXISTS vehicle_name varchar")
    cr.execute("""
        UPDATE wb_logistics_order AS order_record
           SET vehicle_name = COALESCE(
               NULLIF(vehicle.name, ''),
               NULLIF(order_record.plate_no, ''),
               'Vehicle'
           )
          FROM fleet_vehicle AS vehicle
         WHERE order_record.vehicle_id = vehicle.id
           AND COALESCE(order_record.vehicle_name, '') = ''
    """)
    cr.execute("""
        UPDATE wb_logistics_order
           SET vehicle_name = COALESCE(NULLIF(plate_no, ''), 'Vehicle')
         WHERE COALESCE(vehicle_name, '') = ''
    """)
