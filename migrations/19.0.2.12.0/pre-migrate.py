def migrate(cr, version):
    """Copy existing Fleet vehicle names into the manual logistics record field."""
    cr.execute("SELECT to_regclass('wb_logistics_record')")
    if not cr.fetchone()[0]:
        return

    cr.execute("ALTER TABLE wb_logistics_record ADD COLUMN IF NOT EXISTS vehicle_name varchar")
    cr.execute("""
        UPDATE wb_logistics_record AS logistics
           SET vehicle_name = COALESCE(
               NULLIF(vehicle.name, ''),
               NULLIF(logistics.plate_no, '')
           )
          FROM fleet_vehicle AS vehicle
         WHERE logistics.vehicle_id = vehicle.id
           AND COALESCE(logistics.vehicle_name, '') = ''
    """)
    cr.execute("""
        UPDATE wb_logistics_record
           SET vehicle_name = plate_no
         WHERE COALESCE(vehicle_name, '') = ''
           AND COALESCE(plate_no, '') != ''
    """)
