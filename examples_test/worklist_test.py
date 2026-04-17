from pyfluent.worklist import Worklist, create_plate_transfer_worklist

out = create_plate_transfer_worklist(
    source_plate="source",
    dest_plate="dest",
    volume=50,
    num_wells=20,
    liquid_class="Water_Free_Multi"
)

out.print_operations()
out.print_summary()
print(out.to_csv())