"""
XML command generators for Tecan Fluent API.
These generate the exact XML structures that work with the Tecan VisionX API.
"""

from typing import List, Optional, Union, Literal
from pathlib import Path

# Device aliases
FCA_DEVICE_ALIAS = "Instrument=1/Device=LIHA:1"
MCA_DEVICE_ALIAS = "Instrument=1/Device=MCA96:1"
RGA_DEVICE_ALIAS = "Instrument=1/Device=RGA:1"


def make_get_tips_xml(
    diti_type: str = "TOOLTYPE:LiHa.TecanDiTi/TOOLNAME:FCA, 200ul",
    airgap_volume: int = 10,
    airgap_speed: int = 70,
    tip_indices: Optional[List[int]] = None
) -> str:
    """Generate GetTips XML command.
    
    Args:
        diti_type: DiTi type string
        airgap_volume: Air gap volume in µL
        airgap_speed: Air gap speed
        tip_indices: List of tip indices to use (0-7). If None, uses all 8 tips.
    
    Returns:
        XML string for GetTips command
    """
    if tip_indices is None:
        tip_indices = list(range(8))
    
    tips_xml = '\n'.join([
        f'                                                <Object Type="System.Int32"><int>{i}</int></Object>'
        for i in tip_indices
    ])
    
    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "get_tips.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format( 
        tips_xml = tips_xml,
        airgap_volume = airgap_volume,
        airgap_speed = airgap_speed,
        diti_type = diti_type
        )

    return xml_filled


def make_aspirate_xml(
    labware: str,
    volumes: List[int],
    liquid_class: str,
    well_offsets: Optional[List[int]] = None,
    tip_indices: Optional[List[int]] = None
) -> str:
    """Generate Aspirate XML command (V5 format).
    
    Args:
        labware: Labware name
        volumes: List of volumes for each tip (µL)
        liquid_class: Liquid class name
        well_offsets: List of well offsets for each tip. If None, all from well 0.
        tip_indices: List of tip indices to use. If None, uses all tips.
    
    Returns:
        XML string for Aspirate command
    """
    if well_offsets is None:
        well_offsets = [0] * len(volumes)
    if tip_indices is None:
        tip_indices = list(range(len(volumes)))
    
    # Volumes array
    volumes_xml = '\n'.join([
        f'                            <Object Type="System.String"><string>{v}</string></Object>'
        for v in volumes
    ])
    
    # Serialized well indexes (semicolon-separated)
    serialized_wells = ';'.join([str(wo) for wo in well_offsets]) + ';'
    
    # Selected wells string
    if len(set(well_offsets)) == 1:
        # All same well - calculate proper well name
        offset = well_offsets[0]
        col = offset // 8  # Column-major: 8 rows per column
        row = offset % 8
        row_letter = chr(65 + row)  # A=0, B=1, etc.
        well_name = f"{row_letter}{col+1}"
        selected_wells = f"{len(volumes)} * {well_name}"
    else:
        # Multiple different wells - Tecan uses column-major ordering
        well_names = []
        for offset in well_offsets:
            col = offset // 8  # Column-major: 8 rows per column
            row = offset % 8
            row_letter = chr(65 + row)
            well_names.append(f"{row_letter}{col+1}")
        selected_wells = ";".join(well_names)
    
    # Tip indices
    tips_xml = '\n'.join([
        f'                                            <Object Type="System.Int32"><int>{i}</int></Object>'
        for i in tip_indices
    ])
    
    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "aspirate.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format(
        volumes_xml = volumes_xml,
        liquid_class = liquid_class,
        serialized_wells = serialized_wells,
        selected_wells = selected_wells,
        tips_xml = tips_xml,
        labware = labware
        )

    return xml_filled


def make_dispense_xml(
    labware: str,
    volumes: List[int],
    liquid_class: str,
    well_offsets: Optional[List[int]] = None,
    tip_indices: Optional[List[int]] = None
) -> str:
    """Generate Dispense XML command (V6 format).
    
    Args:
        labware: Labware name
        volumes: List of volumes for each tip (µL)
        liquid_class: Liquid class name
        well_offsets: List of well offsets for each tip. If None, all to well 0.
        tip_indices: List of tip indices to use. If None, uses all tips.
    
    Returns:
        XML string for Dispense command
    """
    if well_offsets is None:
        well_offsets = [0] * len(volumes)
    if tip_indices is None:
        tip_indices = list(range(len(volumes)))
    
    volumes_xml = '\n'.join([
        f'                            <Object Type="System.String"><string>{v}</string></Object>'
        for v in volumes
    ])
    
    serialized_wells = ';'.join([str(wo) for wo in well_offsets]) + ';'
    
    if len(set(well_offsets)) == 1:
        # All same well - calculate proper well name
        offset = well_offsets[0]
        col = offset // 8  # Column-major: 8 rows per column
        row = offset % 8
        row_letter = chr(65 + row)  # A=0, B=1, etc.
        well_name = f"{row_letter}{col+1}"
        selected_wells = f"{len(volumes)} * {well_name}"
    else:
        # Multiple different wells - Tecan uses column-major ordering
        well_names = []
        for offset in well_offsets:
            col = offset // 8  # Column-major: 8 rows per column
            row = offset % 8
            row_letter = chr(65 + row)
            well_names.append(f"{row_letter}{col+1}")
        selected_wells = ";".join(well_names)
    
    tips_xml = '\n'.join([
        f'                                            <Object Type="System.Int32"><int>{i}</int></Object>'
        for i in tip_indices
    ])
    
    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "dispense.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format(
        volumes_xml = volumes_xml,
        liquid_class = liquid_class,
        serialized_wells = serialized_wells,
        selected_wells = selected_wells,
        tips_xml = tips_xml,
        labware = labware
        )

    return xml_filled


def make_drop_tips_xml(
    labware: str,
    tip_indices: Optional[List[int]] = None
) -> str:
    """Generate DropTips XML command.
    
    Args:
        labware: Labware name (e.g., waste chute)
        tip_indices: List of tip indices to drop. If None, uses all 8 tips.
    
    Returns:
        XML string for DropTips command
    """
    if tip_indices is None:
        tip_indices = list(range(8))
    
    tips_xml = '\n'.join([
        f'                                            <Object Type="System.Int32"><int>{i}</int></Object>'
        for i in tip_indices
    ])
    
    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "drop_tips.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format(
        tips_xml = tips_xml,
        labware = labware
        )

    return xml_filled

def make_mix_xml(
    labware: str,
    volumes: List[int],
    liquid_class: str,
    cycles: int = 1,
    well_offsets: Optional[List[int]] = None,
    tip_indices: Optional[List[int]] = None
) -> str:
    """Generate Mix XML command (V4 format).

    Args:
        labware: Labware name
        volumes: List of volumes for each tip (µL)
        liquid_class: Liquid class name
        cycles: Number of mix cycles
        well_offsets: List of well offsets for each tip. If None, all in well 0.
        tip_indices: List of tip indices to use. If None, uses all 8 tips.

    Returns:
        XML string for Mix command
    """
    # Convert single values to lists
    if tip_indices is None:
        tip_indices = list(range(8))
    if well_offsets is None:
        well_offsets = [0] * len(tip_indices)

    # Volumes XML
    volumes_xml = '\n'.join([
        f'                            <Object Type="System.String"><string>{v}</string></Object>'
        for v in volumes
    ])

    # Serialized well indexes
    serialized_wells = ';'.join([str(wo) for wo in well_offsets]) + ';'

    # Selected wells string
    if len(set(well_offsets)) == 1:
        # All same well - calculate proper well name
        offset = well_offsets[0]
        col = offset // 8  # Column-major: 8 rows per column
        row = offset % 8
        row_letter = chr(65 + row)  # A=0, B=1, etc.
        well_name = f"{row_letter}{col+1}"
        selected_wells = f"{len(volumes)} * {well_name}"
    else:
        # Multiple different wells - Tecan uses column-major ordering
        well_names = []
        for offset in well_offsets:
            col = offset // 8  # Column-major: 8 rows per column
            row = offset % 8
            row_letter = chr(65 + row)
            well_names.append(f"{row_letter}{col+1}")
        selected_wells = ";".join(well_names)

    # Tip indices XML
    tips_xml = '\n'.join([
        f'                                            <Object Type="System.Int32"><int>{i}</int></Object>'
        for i in tip_indices
    ])


    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "mix.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format(
        cycles = cycles, 
        liquid_class = liquid_class,
        volumes_xml = volumes_xml, 
        serialized_wells = serialized_wells, 
        selected_wells = selected_wells, 
        tips_xml = tips_xml,
        labware = labware
        )

    return xml_filled

def make_empty_tips_xml(
    labware: str,
    liquid_class: str = "Empty Tip",
    well_offsets: Optional[List[int]] = None,
    tip_indices: Optional[List[int]] = None,
) -> str:
    """Generate Empty Tip XML command (V4 format).
    
    Args:
    labware: Labware name
    liquid_class: Liquid class name - default "Empty Tip"
    well_offsets: List of well offset for each tip. If None, all into well 0
    tip_indices: List of tip indices to use. If None, uses 8 tips

    
    """
    # Define default values for tip_indices and well_offsets
    if tip_indices is None:
        tip_indices = list(range(8))
    if well_offsets is None:
        well_offsets = [0] * len(tip_indices)

    # define string with wells
    serialized_wells = ";".join(str(wo) for wo in well_offsets) + ";"

    # Selected wells string
    if len(set(well_offsets)) == 1:
        # All same well - calculate proper well name
        offset = well_offsets[0]
        col = offset // 8  # Column-major: 8 rows per column
        row = offset % 8
        row_letter = chr(65 + row)  # A=0, B=1, etc.
        well_name = f"{row_letter}{col+1}"
        selected_wells = f"{len(tip_indices)} * {well_name}"
    else:
        # Multiple different wells - Tecan uses column-major ordering
        well_names = []
        for offset in well_offsets:
            col = offset // 8  # Column-major: 8 rows per column
            row = offset % 8
            row_letter = chr(65 + row)
            well_names.append(f"{row_letter}{col+1}")
        selected_wells = ";".join(well_names)

    # Tip indices XML
    tips_xml = "\n".join(
        f'                                            <Object Type="System.Int32"><int>{i}</int></Object>'
        for i in tip_indices
    )

    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "empty_tips.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format( 
        serialized_wells = serialized_wells, 
        selected_wells_string = selected_wells, 
        tips_xml = tips_xml,
        labware = labware,
        liquid_class = liquid_class,
        )

    return xml_filled

def make_pick_up_tips_xml(
    labware: str,
    well_offsets: Optional[List[int]] = None,
    tip_indices: Optional[List[int]] = None,
    airgap_volume: int = 10,
    airgap_speed: int = 70,
) -> str:
    """Generate make_pick_up_tips XML command (V5 format).
    
    Args:
        labware: Labware name
        well_offsets: List of well offsets for each tip. If None, the first 8 tips will be used.
        tip_indices: List of tip indices to use. If None, uses all tips.
        airgap_volume: Air gap volume in µL, uses 10 by default.
        airgap_speed: Air gap speed, uses 70 by default.
    
    Returns:
        XML string for pick_up_tips_direct
    """
    if tip_indices is None:
        tip_indices = list(range(8)) # use 8 tips by default
    if well_offsets is None:
        well_offsets = list(range(8)) # use tips starting from A1
    
    # Serialized well indexes (semicolon-separated)
    serialized_wells = ';'.join([str(wo) for wo in well_offsets]) + ';'
    
    # Selected wells string
    # Multiple different wells - Tecan uses column-major ordering
    well_names = []
    for offset in well_offsets:
        col = offset // 8  # Column-major: 8 rows per column
        row = offset % 8
        row_letter = chr(65 + row)
        well_names.append(f"{row_letter}{col+1}")
    selected_wells = ";".join(well_names)
    
    # Tip indices
    tips_xml = '\n'.join([
        f'                                            <Object Type="System.Int32"><int>{i}</int></Object>'
        for i in tip_indices
    ])
    
    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "pick_up_tips.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format(
        serialized_well_indexes = serialized_wells,
        selected_wells = selected_wells,
        tips_xml = tips_xml,
        labware_name = labware,
        airgap_volume = airgap_volume,
        airgap_speed = airgap_speed
        )

    return xml_filled

def make_set_tips_back_xml(
    labware: str,
    well_offsets: Optional[List[int]] = None,
    tip_indices: Optional[List[int]] = None,
) -> str:
    """Generate make_set_tips_back XML command (V5 format).
    
    Args:
        labware: Labware name
        well_offsets: List of well offsets for each tip. If None, uses the first 8 tips by default.
        tip_indices: List of tip indices to use. If None, uses all 8 tips.
    
    Returns:
        XML string for Set Tips Back command
    """
    if tip_indices is None:
        tip_indices = list(range(8)) # use 8 tips by default
    if well_offsets is None:
        well_offsets = list(range(8)) # use tips starting from A1
    
    # Serialized well indexes (semicolon-separated)
    serialized_wells = ';'.join([str(wo) for wo in well_offsets]) + ';'
    
    # Selected wells string
    # Multiple different wells - Tecan uses column-major ordering
    well_names = []
    for offset in well_offsets:
        col = offset // 8  # Column-major: 8 rows per column
        row = offset % 8
        row_letter = chr(65 + row)
        well_names.append(f"{row_letter}{col+1}")
    selected_wells = ";".join(well_names)
    
    # Tip indices
    tips_xml = '\n'.join([
        f'                          <Object Type="System.Int32"><int>{i}</int></Object>'
        for i in tip_indices
    ])
    
    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "set_tips_back.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format(
        serialized_well_indexes = serialized_wells,
        selected_wells = selected_wells,
        tips_xml = tips_xml,
        labware_name = labware
        )

    return xml_filled

def make_reagent_distribution_xml(
    labware_empty_tips: str,
    volumes: int,
    sample_count: int,
    DiTi_type: str,
    DiTi_waste: str,
    labware_source: str,
    labware_target: str,
    liquid_class: str,
    selected_wells_source: Union[int, List[int]],
    selected_wells_target: Union[int, List[int]],
    DynamicDiTiHandling: bool = False,
    DynamicDiTiHandling_rule: str = "20:FCA DiTi 50µl Filtered;80:FCA DiTi 200µl;",
    LiquidClass_EmptyTip: str = "Empty Tip",
    max_tip_reuse: int = 4,
    multi_dispense: int = 12,
    sample_direction: Literal["ColumnWise", "RowWise"] = "ColumnWise",
    number_replicates: int = 1,
    replicate_direction: Literal["ColumnWise", "RowWise"] = "RowWise",
    airgap_volume: int = 10,
    airgap_speed: int = 70,
    tips_per_well_source: int = 8,
    well_offset_source: int = 0,
    tips_per_well_target: int = 1,
    well_offset_target: int = 0,
    tip_indices: List[int] | None = None,
) -> str:
    """Generate Reagent Distribution XML command.

    Args:
        labware_empty_tips: Labware where remaining liquid in tips is discarded.
        volumes: Volume dispensed into each target well (µL).
        sample_count: Number of target wells to dispense into.
        DiTi_type: Identifier of the disposable tip type used by the LiHa.
        DiTi_waste: Waste location where used tips are discarded.
        labware_source: Source labware containing the reagent.
        labware_target: Target labware receiving the reagent.
        liquid_class: Liquid class used for aspiration/dispensing.
        selected_wells_source: Source well index/indices used for aspiration.
        selected_wells_target: List of allowed target wells for dispensing.
        DynamicDiTiHandling: Enable dynamic DiTi tip selection based on volume. Default False.
        DynamicDiTiHandling_rule: Rule defining DiTi type selection based on volume. Default "20:FCA DiTi 50µl Filtered;80:FCA DiTi 200µl;".
        LiquidClass_EmptyTip: Liquid class used when emptying tips. Default "Empty Tip".
        max_tip_reuse: Maximum number of times a disposable tip can be reused. Default 4.
        multi_dispense: Maximum number of dispenses per aspirate step. Default 12.
        sample_direction: Direction of sample processing ("ColumnWise" or "RowWise"). Default "ColumnWise".
        number_replicates: Number of replicate dispenses per sample. Default 1.
        replicate_direction: Direction in which replicates are filled. Default "RowWise".
        airgap_volume: Volume of air aspirated after liquid (µL). Default 10.
        airgap_speed: Speed used when aspirating the air gap. Default 70.
        tips_per_well_source: Number of tips allowed per source well. Default 8.
        well_offset_source: Well offset applied to the source labware. Default 0.
        tips_per_well_target: Number of tips allowed per target well. Default 1.
        well_offset_target: Well offset applied to the target labware. Default 0.
        tip_indices: LiHa tip indices to use (default: all available tips). Default is None, which uses all tips.
    
    Returns:
        XML string for Reagent Distribution command
    """
    # define tip indices if not provided
    if tip_indices is None:
        tip_indices = list(range(8))  # Default to all 8 tips for an 8-channel LiHa

    selected_tips_indexes = "\n".join([f"""             <Object Type="System.Int32"><int>{i}</int></Object>""" for i in tip_indices])

    # transform selected_wells to list if they are provided as single integers
    if isinstance(selected_wells_source, int):
        selected_wells_source = [selected_wells_source]
    if isinstance(selected_wells_target, int):
        selected_wells_target = [selected_wells_target]

    #define well_indexes and strings for source and target: 
    selected_well_indexes_source = "\n".join([f"                    <int>{i}</int>" for i in selected_wells_source])
    selected_well_indexes_target = "\n".join([f"                    <int>{i}</int>" for i in selected_wells_target])
    
    # Selected wells strings for 96 well plates
    if len(selected_wells_source) == 1:
        # All same well - calculate proper well name
        offset = selected_wells_source[0]
        col = offset // 8  # Column-major: 8 rows per column
        row = offset % 8
        row_letter = chr(65 + row)  # A=0, B=1, etc.
        selected_wells_string_source = f"{row_letter}{col+1}"
    else:
        # Multiple different wells - Tecan uses column-major ordering
        well_names = []
        for offset in selected_wells_source:
            col = offset // 8  # Column-major: 8 rows per column
            row = offset % 8
            row_letter = chr(65 + row)
            well_names.append(f"{row_letter}{col+1}")
        selected_wells_string_source = ";".join(well_names)

    if len(selected_wells_target) == 1:
        offset = selected_wells_target[0]
        col = offset // 8  # Column-major: 8 rows per column
        row = offset % 8
        row_letter = chr(65 + row)  # A=0, B=1, etc.
        selected_wells_string_target = f"{row_letter}{col+1}"
    else:
        well_names = []
        for offset in selected_wells_target:
            col = offset // 8  # Column-major: 8 rows per column
            row = offset % 8
            row_letter = chr(65 + row)
            well_names.append(f"{row_letter}{col+1}")
        selected_wells_string_target = ";".join(well_names)    
    
    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "reagent_distribution.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format(
        DynamicDiTiHandling = DynamicDiTiHandling,
        DynamicDiTiHandling_rule = DynamicDiTiHandling_rule,
        labware_empty_tips = labware_empty_tips,
        LiquidClass_EmptyTip = LiquidClass_EmptyTip,
        volumes = volumes,
        max_tip_reuse = max_tip_reuse,
        multi_dispense = multi_dispense,
        sample_count = sample_count,
        sample_direction = sample_direction,
        number_replicates = number_replicates,
        replicate_direction = replicate_direction,
        DiTi_type = DiTi_type,
        DiTi_waste = DiTi_waste,
        airgap_volume = airgap_volume,
        airgap_speed = airgap_speed,
        labware_source = labware_source,
        tips_per_well_source = tips_per_well_source,
        selected_well_indexes_source = selected_well_indexes_source,
        selected_wells_string_source = selected_wells_string_source,
        well_offset_source = well_offset_source,
        labware_target = labware_target,
        tips_per_well_target = tips_per_well_target,
        selected_well_indexes_target = selected_well_indexes_target,
        selected_wells_string_target = selected_wells_string_target,
        well_offset_target = well_offset_target,
        liquid_class = liquid_class,
        selected_tips_indexes = selected_tips_indexes,
        )

    return xml_filled

def make_sample_transfer_xml(
    labware_empty_tips: str,
    volumes: int,
    sample_count: int,
    DiTi_type: str,
    DiTi_waste: str,
    labware_source: str,
    labware_target: str,
    liquid_class: str,
    selected_wells_source: Union[int, List[int]],
    selected_wells_target: Union[int, List[int]],
    DynamicDiTiHandling: bool = False,
    DynamicDiTiHandling_rule: str = "20:FCA DiTi 50µl Filtered;80:FCA DiTi 200µl;",
    pooling: bool = False,
    samples_per_pool: int = 1,
    LiquidClass_EmptyTip: str = "Empty Tip",
    max_tip_reuse: int = 4,
    multi_dispense: int = 12,
    sample_direction: Literal["ColumnWise", "RowWise"] = "ColumnWise",
    number_replicates: int = 1,
    replicate_direction: Literal["ColumnWise", "RowWise"] = "RowWise",
    airgap_volume: int = 10,
    airgap_speed: int = 70,
    tips_per_well_source: int = 8,
    well_offset_source: int = 0,
    tips_per_well_target: int = 1,
    well_offset_target: int = 0,
    tip_indices: List[int] | None = None,
) -> str:
    """Generate Sample Transfer XML command.

    Args:
        labware_empty_tips: Labware where remaining liquid in tips is discarded.
        volumes: Volume dispensed into each target well (µL).
        sample_count: Number of target wells to dispense into.
        DiTi_type: Identifier of the disposable tip type used by the LiHa.
        DiTi_waste: Waste location where used tips are discarded.
        labware_source: Source labware containing the reagent.
        labware_target: Target labware receiving the reagent.
        liquid_class: Liquid class used for aspiration/dispensing.
        selected_wells_source: Source well index/indices used for aspiration.
        selected_wells_target: List of allowed target wells for dispensing.
        DynamicDiTiHandling: Enable dynamic DiTi tip selection based on volume. Default False.
        DynamicDiTiHandling_rule: Rule defining DiTi type selection based on volume. Default "20:FCA DiTi 50µl Filtered;80:FCA DiTi 200µl;".
        pooling: Whether to pool samples. Default False.
        samples_per_pool: Number of samples per pool if pooling is enabled. Default 1.
        LiquidClass_EmptyTip: Liquid class used when emptying tips. Default "Empty Tip".
        max_tip_reuse: Maximum number of times a disposable tip can be reused. Default 4.
        multi_dispense: Maximum number of dispenses per aspirate step. Default 12.
        sample_direction: Direction of sample processing ("ColumnWise" or "RowWise"). Default "ColumnWise".
        number_replicates: Number of replicate dispenses per sample. Default 1.
        replicate_direction: Direction in which replicates are filled. Default "RowWise".
        airgap_volume: Volume of air aspirated after liquid (µL). Default 10.
        airgap_speed: Speed used when aspirating the air gap. Default 70.
        tips_per_well_source: Number of tips allowed per source well. Default 8.
        well_offset_source: Well offset applied to the source labware. Default 0.
        tips_per_well_target: Number of tips allowed per target well. Default 1.
        well_offset_target: Well offset applied to the target labware. Default 0.
        tip_indices: LiHa tip indices to use (default: all available tips). Default is None, which uses all tips.
    
    Returns:
        XML string for Sample Transfer command
    """
    # define tip indices if not provided
    if tip_indices is None:
        tip_indices = list(range(8))  # Default to all 8 tips for an 8-channel LiHa

    selected_tips_indexes = "\n".join([f"""             <Object Type="System.Int32"><int>{i}</int></Object>""" for i in tip_indices])

    # transform selected_wells to list if they are provided as single integers
    if isinstance(selected_wells_source, int):
        selected_wells_source = [selected_wells_source]
    if isinstance(selected_wells_target, int):
        selected_wells_target = [selected_wells_target]

    #define well_indexes and strings for source and target: 
    selected_well_indexes_source = "\n".join([f"                    <int>{i}</int>" for i in selected_wells_source])
    selected_well_indexes_target = "\n".join([f"                    <int>{i}</int>" for i in selected_wells_target])
    
    # Selected wells strings for 96 well plates
    if len(selected_wells_source) == 1:
        # All same well - calculate proper well name
        offset = selected_wells_source[0]
        col = offset // 8  # Column-major: 8 rows per column
        row = offset % 8
        row_letter = chr(65 + row)  # A=0, B=1, etc.
        selected_wells_string_source = f"{row_letter}{col+1}"
    else:
        # Multiple different wells - Tecan uses column-major ordering
        well_names = []
        for offset in selected_wells_source:
            col = offset // 8  # Column-major: 8 rows per column
            row = offset % 8
            row_letter = chr(65 + row)
            well_names.append(f"{row_letter}{col+1}")
        selected_wells_string_source = ";".join(well_names)

    if len(selected_wells_target) == 1:
        offset = selected_wells_target[0]
        col = offset // 8  # Column-major: 8 rows per column
        row = offset % 8
        row_letter = chr(65 + row)  # A=0, B=1, etc.
        selected_wells_string_target = f"{row_letter}{col+1}"
    else:
        well_names = []
        for offset in selected_wells_target:
            col = offset // 8  # Column-major: 8 rows per column
            row = offset % 8
            row_letter = chr(65 + row)
            well_names.append(f"{row_letter}{col+1}")
        selected_wells_string_target = ";".join(well_names)    
    
    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "sample_transfer.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format(
        DynamicDiTiHandling = DynamicDiTiHandling,
        DynamicDiTiHandling_rule = DynamicDiTiHandling_rule,
        pooling = pooling,
        samples_per_pool = samples_per_pool,
        labware_empty_tips = labware_empty_tips,
        LiquidClass_EmptyTip = LiquidClass_EmptyTip,
        volumes = volumes,
        max_tip_reuse = max_tip_reuse,
        multi_dispense = multi_dispense,
        sample_count = sample_count,
        sample_direction = sample_direction,
        number_replicates = number_replicates,
        replicate_direction = replicate_direction,
        DiTi_type = DiTi_type,
        DiTi_waste = DiTi_waste,
        airgap_volume = airgap_volume,
        airgap_speed = airgap_speed,
        labware_source = labware_source,
        tips_per_well_source = tips_per_well_source,
        selected_well_indexes_source = selected_well_indexes_source,
        selected_wells_string_source = selected_wells_string_source,
        well_offset_source = well_offset_source,
        labware_target = labware_target,
        tips_per_well_target = tips_per_well_target,
        selected_well_indexes_target = selected_well_indexes_target,
        selected_wells_string_target = selected_wells_string_target,
        well_offset_target = well_offset_target,
        liquid_class = liquid_class,
        selected_tips_indexes = selected_tips_indexes,
        )

    return xml_filled


def make_wash_xml(
    cleaner: str,
    waste: str,
    liquid_class: str = "Standard Wash",
    waste_volume: int = 30,
    cleaner_volume: int = 4,
    tip_indices: Optional[List[int]] = None,
) -> str:
    """Generate LiHa Wash XML command (V3 format).

    Args:
        cleaner: Name of the cleaner labware (e.g. "Wash Station Shallow Cleaner_1").
            Also used as the command's labware name.
        waste: Name of the waste labware (e.g. "Wash Station Waste_1").
        liquid_class: Liquid class name. Defaults to "Standard Wash".
        waste_volume: Volume dispensed to waste (µL). Defaults to 30.
        cleaner_volume: Volume dispensed to cleaner (µL). Defaults to 4.
        tip_indices: List of tip indices to wash. If None, uses all 8 tips (0-7).

    Returns:
        XML string for Wash command
    """
    if tip_indices is None:
        tip_indices = list(range(8))

    # Tip indices (multi-line <Object>/<int> form required by the wash command parser)
    tips_xml = '\n'.join([
        '                                                    <Object Type="System.Int32">\n'
        f'                                                        <int>{i}</int>\n'
        '                                                    </Object>'
        for i in tip_indices
    ])

    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "wash.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format(
        tips_xml = tips_xml,
        cleaner = cleaner,
        waste = waste,
        liquid_class = liquid_class,
        waste_volume = waste_volume,
        cleaner_volume = cleaner_volume,
        )

    return xml_filled

def make_fca_get_fingers_xml(
    gripper_fingers: str,
) -> str:
    """Generate GetFingers XML command.
    
    Args:
        gripper_fingers: Labware name of gripper fingers
    
    Returns:
        XML string for FCAGetFingers command
    """

    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "fca_get_fingers.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format( 
        gripper_fingers = gripper_fingers
        )

    return xml_filled

def make_fca_drop_fingers_xml(
    gripper_fingers: str | None = None
) -> str:
    """Generate DropFingers XML command.
    
    Args:
        gripper_fingers: Labware name of gripper finger position. If none - uses BackToSource position
    
    Returns:
        XML string for FCADropFingers command
    """

    #if gripper fingers not defined place the mounted ones back to Source, else use the position indicated in gripper_fingers
    if gripper_fingers is None:
        gripper_fingers = ""
        position = "BackToSource"
    else:
        position = "BackToPosition"

    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "fca_drop_fingers.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format(
        gripper_fingers = gripper_fingers,
        position = position
        )

    return xml_filled

def make_rga_get_fingers_xml(
    gripper_fingers: str,
) -> str:
    """Generate RGA GetFingers XML command.

    Args:
        gripper_fingers: Labware name of gripper fingers (e.g. "Centric[001]", "Eccentric[001]")

    Returns:
        XML string for RGA GetFingers command
    """

    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "rga_get_fingers.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format(
        gripper_fingers = gripper_fingers
        )

    return xml_filled

def make_rga_drop_fingers_xml(
    position: str = "BackToSource",
) -> str:
    """Generate RGA DropFingers XML command.

    Args:
        position: Drop position (e.g. "BackToSource")

    Returns:
        XML string for RGA DropFingers command
    """

    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "rga_drop_fingers.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format(
        position = position
        )

    return xml_filled

# ============================================================================
# SCRIPTING / FLOW CONTROL COMMANDS
# ============================================================================

def make_comment_xml(
    text: str,
) -> str:
    """Generate Comment XML command.

    Args:
        text: Comment text to display in the script

    Returns:
        XML string for Comment command
    """

    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "comment.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format(
        text = text
        )

    return xml_filled

def make_wait_xml(
    duration: int,
    display_countdown: bool = True,
) -> str:
    """Generate Wait XML command.

    Args:
        duration: Wait duration in seconds.
        display_countdown: Show a countdown in the runtime controller. Default True.

    Returns:
        XML string for Wait command
    """

    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "wait.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format(
        duration = duration,
        display_countdown = "true" if display_countdown else "false",
        )

    return xml_filled

def make_start_timer_xml(
    timer_number: int = 1,
) -> str:
    """Generate StartTimer XML command.

    Args:
        timer_number: Timer identifier (1-based) to start.

    Returns:
        XML string for StartTimer command
    """

    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "start_timer.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format(
        timer_number = timer_number,
        )

    return xml_filled

def make_wait_for_timer_xml(
    timer_number: int = 1,
    duration: int = 0,
) -> str:
    """Generate WaitForTimer XML command.

    Waits until ``duration`` seconds have elapsed since the matching StartTimer
    fired (returns immediately if that time already passed).

    Args:
        timer_number: Timer identifier (1-based) to wait on.
        duration: Total duration in seconds, measured from the matching StartTimer.

    Returns:
        XML string for WaitForTimer command
    """

    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "wait_for_timer.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format(
        timer_number = timer_number,
        duration = duration,
        )

    return xml_filled

def make_call_subroutine_xml(
    name: str,
    mode: str = "Synchronous",
) -> str:
    """Generate CallSubroutine XML command.

    Args:
        name: Name of the subroutine to call
        mode: Execution mode (e.g. "Synchronous")

    Returns:
        XML string for CallSubroutine command
    """

    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "call_subroutine.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format(
        name = name,
        mode = mode
        )

    return xml_filled

# ============================================================================
# FCA (LiHa) MOVEMENT COMMANDS
# ============================================================================

def make_fca_move_to_position_xml(
    labware: str,
    well_offset: int = 0,
    z_position: Optional[float] = None,
    device_alias: str = FCA_DEVICE_ALIAS,
    tip_indices: Optional[List[int]] = None
) -> str:
    """Generate FCA (LiHa) move to position XML command.
    
    Args:
        labware: Target labware name
        well_offset: Well offset (0-based)
        z_position: Z position in mm (None = safe travel height)
        device_alias: Device alias for FCA
        tip_indices: List of tip indices to move. If None, uses all 8 tips.
    
    Returns:
        XML string for FCA move command
    """
    if tip_indices is None:
        tip_indices = list(range(8))
    
    tips_xml = '\n'.join([
        f'                                            <Object Type="System.Int32"><int>{i}</int></Object>'
        for i in tip_indices
    ])
    
    # Calculate well name from offset (column-major)
    col = well_offset // 8
    row = well_offset % 8
    row_letter = chr(65 + row)
    well_name = f"{row_letter}{col+1}"
    
    z_element = f"<ZPosition>{z_position}</ZPosition>" if z_position is not None else "<ZPosition></ZPosition>"
    
    return f'''<ScriptGroup>
    <Objects>
        <Object Type="Tecan.Core.Instrument.Devices.LiHa.Scripting.LihaMoveToPositionScriptCommandDataV1">
            <LihaMoveToPositionScriptCommandDataV1>
                <OffsetX>0</OffsetX>
                <OffsetY>0</OffsetY>
                {z_element}
                <Data Type="Tecan.Core.Instrument.Devices.LiHa.Scripting.LihaScriptCommandUsingWellSelectionBaseDataV1">
                    <LihaScriptCommandUsingWellSelectionBaseDataV1>
                        <SerializedWellIndexes>{well_offset};</SerializedWellIndexes>
                        <SelectedWellsString>1 * {well_name}</SelectedWellsString>
                        <WellOffset>{well_offset}</WellOffset>
                        <Data Type="Tecan.Core.Instrument.Devices.LiHa.Scripting.LiHaScriptCommandUsingTipSelectionBaseDataV1">
                            <LiHaScriptCommandUsingTipSelectionBaseDataV1>
                                <SerializedTipsIndexes></SerializedTipsIndexes>
                                <SelectedTipsIndexes>
{tips_xml}
                                </SelectedTipsIndexes>
                                <TipMask></TipMask>
                                <TipOffset>0</TipOffset>
                                <TipSpacing>9</TipSpacing>
                                <Data Type="Tecan.Core.Instrument.Devices.LiHa.Scripting.LihaScriptCommandDataV1">
                                    <LihaScriptCommandDataV1>
                                        <Data Type="Tecan.Core.Instrument.Helpers.Scripting.ScriptCommandCommonDataV1">
                                            <ScriptCommandCommonDataV1>
                                                <LabwareName>{labware}</LabwareName>
                                                <Data Type="Tecan.Core.Instrument.Helpers.Scripting.DeviceAliasStatementBaseDataV1">
                                                    <DeviceAliasStatementBaseDataV1>
                                                        <Alias Type="Tecan.Core.Instrument.DeviceAlias.DeviceAlias">
                                                            <DeviceAlias>{device_alias}</DeviceAlias>
                                                        </Alias>
                                                        <ID><AvailableID></AvailableID></ID>
                                                        <Data Type="Tecan.Core.Scripting.Helpers.ScriptStatementBaseDataV1">
                                                            <ScriptStatementBaseDataV1>
                                                                <IsBreakpoint>False</IsBreakpoint>
                                                                <IsDisabledForExecution>False</IsDisabledForExecution>
                                                                <GroupLineNumber>0</GroupLineNumber>
                                                                <LineNumber>1</LineNumber>
                                                            </ScriptStatementBaseDataV1>
                                                        </Data>
                                                    </DeviceAliasStatementBaseDataV1>
                                                </Data>
                                            </ScriptCommandCommonDataV1>
                                        </Data>
                                    </LihaScriptCommandDataV1>
                                </Data>
                            </LiHaScriptCommandUsingTipSelectionBaseDataV1>
                        </Data>
                    </LihaScriptCommandUsingWellSelectionBaseDataV1>
                </Data>
            </LihaMoveToPositionScriptCommandDataV1>
        </Object>
    </Objects>
    <Name></Name>
    <IsBreakpoint>False</IsBreakpoint>
    <IsDisabledForExecution>False</IsDisabledForExecution>
    <LineNumber>0</LineNumber>
</ScriptGroup>'''


def make_fca_move_to_safe_position_xml(
    device_alias: str = FCA_DEVICE_ALIAS
) -> str:
    """Generate FCA (LiHa) move to safe/home position XML command.
    
    Args:
        device_alias: Device alias for FCA
    
    Returns:
        XML string for FCA safe position command
    """
    return f'''<ScriptGroup>
    <Objects>
        <Object Type="Tecan.Core.Instrument.Devices.LiHa.Scripting.LihaMoveToSafePositionScriptCommandDataV1">
            <LihaMoveToSafePositionScriptCommandDataV1>
                <Data Type="Tecan.Core.Instrument.Devices.LiHa.Scripting.LihaScriptCommandDataV1">
                    <LihaScriptCommandDataV1>
                        <Data Type="Tecan.Core.Instrument.Helpers.Scripting.ScriptCommandCommonDataV1">
                            <ScriptCommandCommonDataV1>
                                <LabwareName></LabwareName>
                                <Data Type="Tecan.Core.Instrument.Helpers.Scripting.DeviceAliasStatementBaseDataV1">
                                    <DeviceAliasStatementBaseDataV1>
                                        <Alias Type="Tecan.Core.Instrument.DeviceAlias.DeviceAlias">
                                            <DeviceAlias>{device_alias}</DeviceAlias>
                                        </Alias>
                                        <ID><AvailableID></AvailableID></ID>
                                        <Data Type="Tecan.Core.Scripting.Helpers.ScriptStatementBaseDataV1">
                                            <ScriptStatementBaseDataV1>
                                                <IsBreakpoint>False</IsBreakpoint>
                                                <IsDisabledForExecution>False</IsDisabledForExecution>
                                                <GroupLineNumber>0</GroupLineNumber>
                                                <LineNumber>1</LineNumber>
                                            </ScriptStatementBaseDataV1>
                                        </Data>
                                    </DeviceAliasStatementBaseDataV1>
                                </Data>
                            </ScriptCommandCommonDataV1>
                        </Data>
                    </LihaScriptCommandDataV1>
                </Data>
            </LihaMoveToSafePositionScriptCommandDataV1>
        </Object>
    </Objects>
    <Name></Name>
    <IsBreakpoint>False</IsBreakpoint>
    <IsDisabledForExecution>False</IsDisabledForExecution>
    <LineNumber>0</LineNumber>
</ScriptGroup>'''


# ============================================================================
# MCA (96-CHANNEL) MOVEMENT COMMANDS  
# ============================================================================

def make_mca_get_tips_xml(
    diti_type: str = "TOOLTYPE:LiHa.TecanDiTi/TOOLNAME:MCA, 150ul Filtered SBS",
    airgap_volume: int = 10,
    airgap_speed: int = 70,
    device_alias: str = MCA_DEVICE_ALIAS
) -> str:
    """Generate MCA GetTips XML command.
    
    Args:
        diti_type: DiTi type string for MCA tips
        airgap_volume: Air gap volume in µL
        airgap_speed: Air gap speed
        device_alias: Device alias for MCA
    
    Returns:
        XML string for MCA GetTips command
    """
    return f'''<ScriptGroup>
    <Objects>
        <Object Type="Tecan.Core.Instrument.Devices.MCA.Scripting.McaGetTipsScriptCommandDataV2">
            <McaGetTipsScriptCommandDataV2>
                <Data Type="Tecan.Core.Instrument.Devices.MCA.Scripting.McaScriptCommandDataV1">
                    <McaScriptCommandDataV1>
                        <Data Type="Tecan.Core.Instrument.Helpers.Scripting.ScriptCommandCommonDataV1">
                            <ScriptCommandCommonDataV1>
                                <LabwareName></LabwareName>
                                <Data Type="Tecan.Core.Instrument.Helpers.Scripting.DeviceAliasStatementBaseDataV1">
                                    <DeviceAliasStatementBaseDataV1>
                                        <Alias Type="Tecan.Core.Instrument.DeviceAlias.DeviceAlias">
                                            <DeviceAlias>{device_alias}</DeviceAlias>
                                        </Alias>
                                        <ID><AvailableID></AvailableID></ID>
                                        <Data Type="Tecan.Core.Scripting.Helpers.ScriptStatementBaseDataV1">
                                            <ScriptStatementBaseDataV1>
                                                <IsBreakpoint>False</IsBreakpoint>
                                                <IsDisabledForExecution>False</IsDisabledForExecution>
                                                <GroupLineNumber>0</GroupLineNumber>
                                                <LineNumber>1</LineNumber>
                                            </ScriptStatementBaseDataV1>
                                        </Data>
                                    </DeviceAliasStatementBaseDataV1>
                                </Data>
                            </ScriptCommandCommonDataV1>
                        </Data>
                    </McaScriptCommandDataV1>
                </Data>
                <AirgapVolume>{airgap_volume}</AirgapVolume>
                <AirgapSpeed>{airgap_speed}</AirgapSpeed>
                <DitiType><AvailableID>{diti_type}</AvailableID></DitiType>
                <UseNextPosition>True</UseNextPosition>
            </McaGetTipsScriptCommandDataV2>
        </Object>
    </Objects>
    <Name></Name>
    <IsBreakpoint>False</IsBreakpoint>
    <IsDisabledForExecution>False</IsDisabledForExecution>
    <LineNumber>0</LineNumber>
</ScriptGroup>'''


def make_mca_drop_tips_xml(
    labware: str,
    device_alias: str = MCA_DEVICE_ALIAS
) -> str:
    """Generate MCA DropTips XML command.
    
    Args:
        labware: Labware name (e.g., waste chute)
        device_alias: Device alias for MCA
    
    Returns:
        XML string for MCA DropTips command
    """
    return f'''<ScriptGroup>
    <Objects>
        <Object Type="Tecan.Core.Instrument.Devices.MCA.Scripting.McaDropTipsScriptCommandDataV1">
            <McaDropTipsScriptCommandDataV1>
                <Data Type="Tecan.Core.Instrument.Devices.MCA.Scripting.McaScriptCommandDataV1">
                    <McaScriptCommandDataV1>
                        <Data Type="Tecan.Core.Instrument.Helpers.Scripting.ScriptCommandCommonDataV1">
                            <ScriptCommandCommonDataV1>
                                <LabwareName>{labware}</LabwareName>
                                <Data Type="Tecan.Core.Instrument.Helpers.Scripting.DeviceAliasStatementBaseDataV1">
                                    <DeviceAliasStatementBaseDataV1>
                                        <Alias Type="Tecan.Core.Instrument.DeviceAlias.DeviceAlias">
                                            <DeviceAlias>{device_alias}</DeviceAlias>
                                        </Alias>
                                        <ID><AvailableID></AvailableID></ID>
                                        <Data Type="Tecan.Core.Scripting.Helpers.ScriptStatementBaseDataV1">
                                            <ScriptStatementBaseDataV1>
                                                <IsBreakpoint>False</IsBreakpoint>
                                                <IsDisabledForExecution>False</IsDisabledForExecution>
                                                <GroupLineNumber>0</GroupLineNumber>
                                                <LineNumber>1</LineNumber>
                                            </ScriptStatementBaseDataV1>
                                        </Data>
                                    </DeviceAliasStatementBaseDataV1>
                                </Data>
                            </ScriptCommandCommonDataV1>
                        </Data>
                    </McaScriptCommandDataV1>
                </Data>
            </McaDropTipsScriptCommandDataV1>
        </Object>
    </Objects>
    <Name></Name>
    <IsBreakpoint>False</IsBreakpoint>
    <IsDisabledForExecution>False</IsDisabledForExecution>
    <LineNumber>0</LineNumber>
</ScriptGroup>'''


def make_mca_aspirate_xml(
    labware: str,
    volume: int,
    liquid_class: str,
    well_offset: int = 0,
    device_alias: str = MCA_DEVICE_ALIAS
) -> str:
    """Generate MCA Aspirate XML command.
    
    Args:
        labware: Labware name
        volume: Volume to aspirate in µL (same for all 96 channels)
        liquid_class: Liquid class name
        well_offset: Well offset (0-based, typically 0 for full plate)
        device_alias: Device alias for MCA
    
    Returns:
        XML string for MCA Aspirate command
    """
    return f'''<ScriptGroup>
    <Objects>
        <Object Type="Tecan.Core.Instrument.Devices.MCA.Scripting.McaAspirateScriptCommandDataV3">
            <McaAspirateScriptCommandDataV3>
                <OffsetX>0</OffsetX>
                <OffsetY>0</OffsetY>
                <Data Type="Tecan.Core.Instrument.Devices.MCA.Scripting.McaPipettingScriptCommandDataV4">
                    <McaPipettingScriptCommandDataV4>
                        <Volume>{volume}</Volume>
                        <FlowRate></FlowRate>
                        <LiquidClassSelectionMode>
                            <LiquidClassSelectionMode>SingleByName</LiquidClassSelectionMode>
                        </LiquidClassSelectionMode>
                        <LiquidClassNameBySelection>{liquid_class}</LiquidClassNameBySelection>
                        <LiquidClassNameByExpression></LiquidClassNameByExpression>
                        <Data Type="Tecan.Core.Instrument.Devices.MCA.Scripting.McaScriptCommandUsingWellSelectionDataV1">
                            <McaScriptCommandUsingWellSelectionDataV1>
                                <WellOffset>{well_offset}</WellOffset>
                                <Data Type="Tecan.Core.Instrument.Devices.MCA.Scripting.McaScriptCommandDataV1">
                                    <McaScriptCommandDataV1>
                                        <Data Type="Tecan.Core.Instrument.Helpers.Scripting.ScriptCommandCommonDataV1">
                                            <ScriptCommandCommonDataV1>
                                                <LabwareName>{labware}</LabwareName>
                                                <Data Type="Tecan.Core.Instrument.Helpers.Scripting.DeviceAliasStatementBaseDataV1">
                                                    <DeviceAliasStatementBaseDataV1>
                                                        <Alias Type="Tecan.Core.Instrument.DeviceAlias.DeviceAlias">
                                                            <DeviceAlias>{device_alias}</DeviceAlias>
                                                        </Alias>
                                                        <ID><AvailableID></AvailableID></ID>
                                                        <Data Type="Tecan.Core.Scripting.Helpers.ScriptStatementBaseDataV1">
                                                            <ScriptStatementBaseDataV1>
                                                                <IsBreakpoint>False</IsBreakpoint>
                                                                <IsDisabledForExecution>False</IsDisabledForExecution>
                                                                <GroupLineNumber>0</GroupLineNumber>
                                                                <LineNumber>1</LineNumber>
                                                            </ScriptStatementBaseDataV1>
                                                        </Data>
                                                    </DeviceAliasStatementBaseDataV1>
                                                </Data>
                                            </ScriptCommandCommonDataV1>
                                        </Data>
                                    </McaScriptCommandDataV1>
                                </Data>
                            </McaScriptCommandUsingWellSelectionDataV1>
                        </Data>
                    </McaPipettingScriptCommandDataV4>
                </Data>
            </McaAspirateScriptCommandDataV3>
        </Object>
    </Objects>
    <Name></Name>
    <IsBreakpoint>False</IsBreakpoint>
    <IsDisabledForExecution>False</IsDisabledForExecution>
    <LineNumber>0</LineNumber>
</ScriptGroup>'''


def make_mca_dispense_xml(
    labware: str,
    volume: int,
    liquid_class: str,
    well_offset: int = 0,
    device_alias: str = MCA_DEVICE_ALIAS
) -> str:
    """Generate MCA Dispense XML command.
    
    Args:
        labware: Labware name
        volume: Volume to dispense in µL (same for all 96 channels)
        liquid_class: Liquid class name
        well_offset: Well offset (0-based, typically 0 for full plate)
        device_alias: Device alias for MCA
    
    Returns:
        XML string for MCA Dispense command
    """
    return f'''<ScriptGroup>
    <Objects>
        <Object Type="Tecan.Core.Instrument.Devices.MCA.Scripting.McaDispenseScriptCommandDataV3">
            <McaDispenseScriptCommandDataV3>
                <OffsetX>0</OffsetX>
                <OffsetY>0</OffsetY>
                <Data Type="Tecan.Core.Instrument.Devices.MCA.Scripting.McaPipettingScriptCommandDataV4">
                    <McaPipettingScriptCommandDataV4>
                        <Volume>{volume}</Volume>
                        <FlowRate></FlowRate>
                        <LiquidClassSelectionMode>
                            <LiquidClassSelectionMode>SingleByName</LiquidClassSelectionMode>
                        </LiquidClassSelectionMode>
                        <LiquidClassNameBySelection>{liquid_class}</LiquidClassNameBySelection>
                        <LiquidClassNameByExpression></LiquidClassNameByExpression>
                        <Data Type="Tecan.Core.Instrument.Devices.MCA.Scripting.McaScriptCommandUsingWellSelectionDataV1">
                            <McaScriptCommandUsingWellSelectionDataV1>
                                <WellOffset>{well_offset}</WellOffset>
                                <Data Type="Tecan.Core.Instrument.Devices.MCA.Scripting.McaScriptCommandDataV1">
                                    <McaScriptCommandDataV1>
                                        <Data Type="Tecan.Core.Instrument.Helpers.Scripting.ScriptCommandCommonDataV1">
                                            <ScriptCommandCommonDataV1>
                                                <LabwareName>{labware}</LabwareName>
                                                <Data Type="Tecan.Core.Instrument.Helpers.Scripting.DeviceAliasStatementBaseDataV1">
                                                    <DeviceAliasStatementBaseDataV1>
                                                        <Alias Type="Tecan.Core.Instrument.DeviceAlias.DeviceAlias">
                                                            <DeviceAlias>{device_alias}</DeviceAlias>
                                                        </Alias>
                                                        <ID><AvailableID></AvailableID></ID>
                                                        <Data Type="Tecan.Core.Scripting.Helpers.ScriptStatementBaseDataV1">
                                                            <ScriptStatementBaseDataV1>
                                                                <IsBreakpoint>False</IsBreakpoint>
                                                                <IsDisabledForExecution>False</IsDisabledForExecution>
                                                                <GroupLineNumber>0</GroupLineNumber>
                                                                <LineNumber>1</LineNumber>
                                                            </ScriptStatementBaseDataV1>
                                                        </Data>
                                                    </DeviceAliasStatementBaseDataV1>
                                                </Data>
                                            </ScriptCommandCommonDataV1>
                                        </Data>
                                    </McaScriptCommandDataV1>
                                </Data>
                            </McaScriptCommandUsingWellSelectionDataV1>
                        </Data>
                    </McaPipettingScriptCommandDataV4>
                </Data>
            </McaDispenseScriptCommandDataV3>
        </Object>
    </Objects>
    <Name></Name>
    <IsBreakpoint>False</IsBreakpoint>
    <IsDisabledForExecution>False</IsDisabledForExecution>
    <LineNumber>0</LineNumber>
</ScriptGroup>'''


def make_mca_move_to_safe_position_xml(
    device_alias: str = MCA_DEVICE_ALIAS
) -> str:
    """Generate MCA move to safe/home position XML command.
    
    Args:
        device_alias: Device alias for MCA
    
    Returns:
        XML string for MCA safe position command
    """
    return f'''<ScriptGroup>
    <Objects>
        <Object Type="Tecan.Core.Instrument.Devices.MCA.Scripting.McaMoveToSafePositionScriptCommandDataV1">
            <McaMoveToSafePositionScriptCommandDataV1>
                <Data Type="Tecan.Core.Instrument.Devices.MCA.Scripting.McaScriptCommandDataV1">
                    <McaScriptCommandDataV1>
                        <Data Type="Tecan.Core.Instrument.Helpers.Scripting.ScriptCommandCommonDataV1">
                            <ScriptCommandCommonDataV1>
                                <LabwareName></LabwareName>
                                <Data Type="Tecan.Core.Instrument.Helpers.Scripting.DeviceAliasStatementBaseDataV1">
                                    <DeviceAliasStatementBaseDataV1>
                                        <Alias Type="Tecan.Core.Instrument.DeviceAlias.DeviceAlias">
                                            <DeviceAlias>{device_alias}</DeviceAlias>
                                        </Alias>
                                        <ID><AvailableID></AvailableID></ID>
                                        <Data Type="Tecan.Core.Scripting.Helpers.ScriptStatementBaseDataV1">
                                            <ScriptStatementBaseDataV1>
                                                <IsBreakpoint>False</IsBreakpoint>
                                                <IsDisabledForExecution>False</IsDisabledForExecution>
                                                <GroupLineNumber>0</GroupLineNumber>
                                                <LineNumber>1</LineNumber>
                                            </ScriptStatementBaseDataV1>
                                        </Data>
                                    </DeviceAliasStatementBaseDataV1>
                                </Data>
                            </ScriptCommandCommonDataV1>
                        </Data>
                    </McaScriptCommandDataV1>
                </Data>
            </McaMoveToSafePositionScriptCommandDataV1>
        </Object>
    </Objects>
    <Name></Name>
    <IsBreakpoint>False</IsBreakpoint>
    <IsDisabledForExecution>False</IsDisabledForExecution>
    <LineNumber>0</LineNumber>
</ScriptGroup>'''


# ============================================================================
# MCA (384-CHANNEL) MOVEMENT COMMANDS  
# ============================================================================

def make_mca384_move_xml(
        movement_type: str,
        movement_distance: int,
        movement_speed: int = 100,
        Z_offset: int = 0,
        Z_position: str = "ZTravel",
        adapter_plate: str = "Nothing mounted",
        labware: str = "",
        first_x_tip: int | str = "",
        first_y_tip: int | str = "",
        last_x_tip: int | str = "",
        last_y_tip: int | str = "",
):
    """
    Generate MCA384_move XML command.

    Args:
    movement_type : str
        The type of movement to perform. 
        Options: moveXonly, moveYonly, moveZonly, LocalZTravel, GlobalZTravel
    movement_distance : int
        Distance to move (in mm).
    movement_speed : int, default=100
        Speed of the movement.
    Z_offset: int, default 0
        Z-offset from final Z-position.
    Z_position: str, default ZTravel.
        Z_position after movement.
        Options: ZTravel, ZStart, ZDispense, ZMax, ZBottom
    adapter_plate : str, default=Nothing mounted
        Name of the adapter plate mounted on the MCA384 head.
        Options: Nothing mounted, 384 Tips, 384 Tips Combo (Partial Tips), 96 MCA384 Tips, 96 MCA96 Tips, EVA (Extended Volume)
    labware : str, default=""
        Name of the labware plate to target. Needed for LocalZTravel and GlobalZTravel.
    first_x_tip : int | str, default=""
        X-coordinate of the first tip mounted. Needed for LocalZTravel and GlobalZTravel.
    first_y_tip : int | str, default=""
        Y-coordinate of the first tip mounted. Needed for LocalZTravel and GlobalZTravel.
    last_x_tip : int | str, default=""
        X-coordinate of the last tip mounted. Needed for LocalZTravel and GlobalZTravel.
    last_y_tip : int | str, default=""
        Y-coordinate of the last tip mounted. Needed for LocalZTravel and GlobalZTravel.

    Returns:
        The XML string for MCA384_move command.
    """
    
    # mapping adapter_plate to adapter_name:
    ADAPTER_LOOKUP = {
        "384 Tips Combo (Partial Tips)": "DiTi384.Combo",
        "384 Tips": "DiTi384",
        "96 MCA384 Tips": "DiTi96.Combo",
        "96 MCA96 Tips": "DiTi96",
        "EVA (Extended Volume)": "DiTi96.ExtVol",
        "Nothing mounted": "NoAdapter"
    }
    adapter_name = ADAPTER_LOOKUP[adapter_plate]

    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "mca384_move.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    xml_filled = xml_template.format( 
        movement_type = movement_type,
        movement_speed = movement_speed,
        movement_distance = movement_distance,
        Z_offset = Z_offset,
        Z_position = Z_position,
        adapter_plate = adapter_plate,
        adapter_name = adapter_name,
        labware = labware,
        first_x_tip = first_x_tip,
        first_y_tip = first_y_tip,
        last_x_tip = last_x_tip,
        last_y_tip = last_y_tip,
        )

    return xml_filled


def make_mca384_get_headadapter_xml(
    labware: str,
    airgap: int = 0
) -> str:
    """Generate MCA Get Head Adapter XML command.
    
    Args:
        labware: Head adapter to get
        airgap: The volume for the air gap in microliters. Default is 0.
    
    Returns:
        XML string for MCAGetHeadadapter command
    """

    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "mca384_get_adapter.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format( 
        labware = labware,
        airgap = airgap
        )

    return xml_filled


def make_mca384_get_tips_xml(
    DiTis: str,
    adapter_plate: str,
    blowout_airgap: int = 0,
    columns: int | None = None,
    rows: int | None = None,
    tip_row: int = 1,
    tip_col: int = 1
) -> str:
    """Generate MCA GetTips XML command.
    
    Args:
        DiTis : str
            Name of the DiTi type to use.
        adapter_plate : str
            Name of the adapter plate mounted on the MCA384 head.
            Options: 384 Tips, 384 Tips Combo (Partial Tips), 96 MCA384 Tips, 96 MCA96 Tips, EVA (Extended Volume)
        blowout_airgap : int, default=0
            Airgap volume (in µL) to apply during tip blowout.
        columns : int | None
            Number of columns to pick up (partial tip pickup). 
            Can be None if not limiting columns. Either `columns` or `rows` can be defined.
        rows : int | None
            Number of rows to pick up (partial tip pickup). 
            Can be None if not limiting rows. Either `columns` or `rows` can be defined.
        tip_row : int, default=1
            Row index of the first tip to pick up.
        tip_col : int, default=1
            Column index of the first tip to pick up.
    
    Returns:
        XML string for GetTips command.
    """

    # mapping adapter_plate to adapter_name:
    ADAPTER_LOOKUP = {
        "384 Tips Combo (Partial Tips)": "DiTi384.Combo",
        "384 Tips": "DiTi384",
        "96 MCA384 Tips": "DiTi96.Combo",
        "96 MCA96 Tips": "DiTi96",
        "EVA (Extended Volume)": "DiTi96.ExtVol"
    }
    adapter_name = ADAPTER_LOOKUP[adapter_plate]

    # mapping adapter → geometry + mounting behavior
    ADAPTER_GEOMETRY = {
        "DiTi384": (24, 16, 4.5, "false"),
        "DiTi384.Combo": (24, 16, 4.5, "false"),
        "DiTi96.Combo": (24, 16, 4.5, "false"),  # still 384 geometry
        "DiTi96": (12, 8, 9, "true"),
        "DiTi96.ExtVol": (12, 8, 9, "true"),
    }

    tip_x_count, tip_y_count, tip_spacing, Mount_DiTis = ADAPTER_GEOMETRY[adapter_name]

    # Define Tip Pick up layout
    # start position 
    first_x_tip = tip_col
    first_y_tip = tip_row

    #End positions
    last_x_tip = tip_x_count if columns is None else tip_col + columns - 1
    last_y_tip = tip_y_count if rows is None else tip_row + rows - 1

    # define columns and rows for xml
    columns = columns if columns is not None else 0
    rows = rows if rows is not None else 0

    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "mca384_get_tips.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format( 
        blowout_airgap = blowout_airgap,
        DiTis = DiTis,
        columns = columns,
        rows = rows,
        adapter_plate = adapter_plate,
        adapter_name = adapter_name,
        Mount_DiTis = Mount_DiTis,
        tip_spacing = tip_spacing,
        tip_x_count = tip_x_count,
        tip_y_count = tip_y_count,
        first_x_tip = first_x_tip,
        first_y_tip = first_y_tip,
        last_x_tip = last_x_tip,
        last_y_tip = last_y_tip,
    )

    return xml_filled

def make_mca384_drop_tips_xml(
    labware: str,
    adapter_plate: str,
) -> str:
    """Generate MCA DropTips XML command.
    
    Args:
        labware : str
            Name of the waste.
        adapter_plate : str
            Name of the adapter plate mounted on the MCA384 head.
            Options: 384 Tips, 384 Tips Combo (Partial Tips), 96 MCA384 Tips, 96 MCA96 Tips, EVA (Extended Volume)
    
    Returns:
        XML string for DropTips command.
    """

    # mapping adapter_plate to adapter_name:
    ADAPTER_LOOKUP = {
        "384 Tips Combo (Partial Tips)": "DiTi384.Combo",
        "384 Tips": "DiTi384",
        "96 MCA384 Tips": "DiTi96.Combo",
        "96 MCA96 Tips": "DiTi96",
        "EVA (Extended Volume)": "DiTi96.ExtVol"
    }
    adapter_name = ADAPTER_LOOKUP[adapter_plate]

    # mapping adapter → geometry + mounting behavior
    ADAPTER_GEOMETRY = {
        "DiTi384": (24, 16, 4.5, "false"),
        "DiTi384.Combo": (24, 16, 4.5, "false"),
        "DiTi96.Combo": (24, 16, 4.5, "false"),  # still 384 geometry
        "DiTi96": (12, 8, 9, "true"),
        "DiTi96.ExtVol": (12, 8, 9, "true"),
    }

    tip_x_count, tip_y_count, tip_spacing, Mount_DiTis = ADAPTER_GEOMETRY[adapter_name]

    # Define Tip Pick up layout
    # start position 
    first_x_tip = 1
    first_y_tip = 1

    # End positions
    last_x_tip = tip_x_count 
    last_y_tip = tip_y_count 

    # Define columns and rows
    columns = tip_x_count
    rows = tip_y_count

    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "mca384_drop_tips.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format(
        labware = labware,
        adapter_plate = adapter_plate,
        adapter_name = adapter_name,
        Mount_DiTis = Mount_DiTis,
        columns = columns,
        rows = rows,
        tip_spacing = tip_spacing,
        tip_x_count = tip_x_count,
        tip_y_count = tip_y_count,
        first_x_tip = first_x_tip,
        first_y_tip = first_y_tip,
        last_x_tip = last_x_tip,
        last_y_tip = last_y_tip,
    )

    return xml_filled


def make_mca384_drop_headadapter_xml(
    labware: str = "",
    airgap: int = 0
) -> str:
    """Generate MCA Drop Head Adapter XML command.
    
    Args:
        labware: New head adapter to get after drop off. Default is "".
        airgap: The volume for the air gap in microliters. Default is 0.
    
    Returns:
        XML string for mca384_drop_headadapter command
    """

    # If new head adapter is provided in labware, pick it up.
    new_adapter = "true" if labware else "false"


    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "mca384_drop_adapter.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format( 
        labware = labware,
        airgap = airgap,
        new_adapter = new_adapter
        )

    return xml_filled

# ============================================================================
# MCA384 PIPETTING & TIP COMMANDS (aspirate / dispense / mix / pick-up / set-back)
# ============================================================================

def make_mca384_aspirate_xml(
    labware: str,
    volume: float,
    liquid_class: str,
    adapter_plate: str,
    selected_wells: list | None = None,
) -> str:
    """Generate an MCA384 Aspirate XML command.

    Args:
        labware: Source labware name.
        volume: Volume to aspirate per tip (µL).
        liquid_class: Liquid class name.
        adapter_plate: Mounted adapter (e.g. "96 MCA96 Tips", "384 Tips").
        selected_wells: 0-based well indices to aspirate from. None = full plate.

    Returns:
        XML string for the Aspirate command.
    """

    # mapping adapter_plate to adapter_name:
    ADAPTER_LOOKUP = {
        "384 Tips Combo (Partial Tips)": "DiTi384.Combo",
        "384 Tips": "DiTi384",
        "96 MCA384 Tips": "DiTi96.Combo",
        "96 MCA96 Tips": "DiTi96",
        "EVA (Extended Volume)": "DiTi96.ExtVol"
    }
    adapter_name = ADAPTER_LOOKUP[adapter_plate]

    # mapping adapter → geometry (x_count, y_count, spacing, can_mount, sort_number)
    ADAPTER_GEOMETRY = {
        "DiTi384": (24, 16, 4.5, "false", 20),
        "DiTi384.Combo": (24, 16, 4.5, "false", 20),
        "DiTi96.Combo": (24, 16, 4.5, "true", 30),
        "DiTi96": (12, 8, 9, "true", 40),
        "DiTi96.ExtVol": (12, 8, 9, "true", 50),
    }
    tip_x_count, tip_y_count, tip_spacing, can_mount, sort_number = ADAPTER_GEOMETRY[adapter_name]

    # full-plate tip block
    first_x_tip = 1
    first_y_tip = 1
    last_x_tip = tip_x_count
    last_y_tip = tip_y_count

    # build the <SelectedWellIndexes> block (empty element = full plate; the
    # element must always be present or FluentControl rejects the GenericCommand)
    if selected_wells:
        objects = "".join(
            f'<Object Type="System.Int32"><int>{int(w)}</int></Object>'
            for w in selected_wells
        )
        selected_well_indexes = f"<SelectedWellIndexes>{objects}</SelectedWellIndexes>\n                                "
    else:
        selected_well_indexes = "<SelectedWellIndexes />\n                                "

    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "mca384_aspirate.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format(
        labware = labware,
        volume = volume,
        liquid_class = liquid_class,
        adapter_plate = adapter_plate,
        adapter_name = adapter_name,
        can_mount = can_mount,
        sort_number = sort_number,
        tip_x_count = tip_x_count,
        tip_y_count = tip_y_count,
        tip_spacing = tip_spacing,
        first_x_tip = first_x_tip,
        first_y_tip = first_y_tip,
        last_x_tip = last_x_tip,
        last_y_tip = last_y_tip,
        selected_well_indexes = selected_well_indexes,
    )

    return xml_filled


def make_mca384_dispense_xml(
    labware: str,
    volume: float,
    liquid_class: str,
    adapter_plate: str,
    selected_wells: list | None = None,
) -> str:
    """Generate an MCA384 Dispense XML command.

    Args:
        labware: Target labware name.
        volume: Volume to dispense per tip (µL).
        liquid_class: Liquid class name.
        adapter_plate: Mounted adapter (e.g. "96 MCA96 Tips", "384 Tips").
        selected_wells: 0-based well indices to dispense into. None = full plate.

    Returns:
        XML string for the Dispense command.
    """

    # mapping adapter_plate to adapter_name:
    ADAPTER_LOOKUP = {
        "384 Tips Combo (Partial Tips)": "DiTi384.Combo",
        "384 Tips": "DiTi384",
        "96 MCA384 Tips": "DiTi96.Combo",
        "96 MCA96 Tips": "DiTi96",
        "EVA (Extended Volume)": "DiTi96.ExtVol"
    }
    adapter_name = ADAPTER_LOOKUP[adapter_plate]

    # mapping adapter → geometry (x_count, y_count, spacing, can_mount, sort_number)
    ADAPTER_GEOMETRY = {
        "DiTi384": (24, 16, 4.5, "false", 20),
        "DiTi384.Combo": (24, 16, 4.5, "false", 20),
        "DiTi96.Combo": (24, 16, 4.5, "true", 30),
        "DiTi96": (12, 8, 9, "true", 40),
        "DiTi96.ExtVol": (12, 8, 9, "true", 50),
    }
    tip_x_count, tip_y_count, tip_spacing, can_mount, sort_number = ADAPTER_GEOMETRY[adapter_name]

    # full-plate tip block
    first_x_tip = 1
    first_y_tip = 1
    last_x_tip = tip_x_count
    last_y_tip = tip_y_count

    # build the <SelectedWellIndexes> block (empty element = full plate; the
    # element must always be present or FluentControl rejects the GenericCommand)
    if selected_wells:
        objects = "".join(
            f'<Object Type="System.Int32"><int>{int(w)}</int></Object>'
            for w in selected_wells
        )
        selected_well_indexes = f"<SelectedWellIndexes>{objects}</SelectedWellIndexes>\n                                "
    else:
        selected_well_indexes = "<SelectedWellIndexes />\n                                "

    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "mca384_dispense.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format(
        labware = labware,
        volume = volume,
        liquid_class = liquid_class,
        adapter_plate = adapter_plate,
        adapter_name = adapter_name,
        can_mount = can_mount,
        sort_number = sort_number,
        tip_x_count = tip_x_count,
        tip_y_count = tip_y_count,
        tip_spacing = tip_spacing,
        first_x_tip = first_x_tip,
        first_y_tip = first_y_tip,
        last_x_tip = last_x_tip,
        last_y_tip = last_y_tip,
        selected_well_indexes = selected_well_indexes,
    )

    return xml_filled


def make_mca384_mix_xml(
    labware: str,
    volume: float,
    liquid_class: str,
    adapter_plate: str,
    cycles: int = 1,
    selected_wells: list | None = None,
) -> str:
    """Generate an MCA384 Mix XML command.

    Args:
        labware: Labware to mix in.
        volume: Volume aspirated/dispensed per mix cycle (µL).
        liquid_class: Liquid class name.
        adapter_plate: Mounted adapter (e.g. "384 Tips").
        cycles: Number of mix cycles.
        selected_wells: 0-based well indices to mix. None = full plate.

    Returns:
        XML string for the Mix command.
    """

    # mapping adapter_plate to adapter_name:
    ADAPTER_LOOKUP = {
        "384 Tips Combo (Partial Tips)": "DiTi384.Combo",
        "384 Tips": "DiTi384",
        "96 MCA384 Tips": "DiTi96.Combo",
        "96 MCA96 Tips": "DiTi96",
        "EVA (Extended Volume)": "DiTi96.ExtVol"
    }
    adapter_name = ADAPTER_LOOKUP[adapter_plate]

    # mapping adapter → geometry (x_count, y_count, spacing, can_mount, sort_number)
    ADAPTER_GEOMETRY = {
        "DiTi384": (24, 16, 4.5, "false", 20),
        "DiTi384.Combo": (24, 16, 4.5, "false", 20),
        "DiTi96.Combo": (24, 16, 4.5, "true", 30),
        "DiTi96": (12, 8, 9, "true", 40),
        "DiTi96.ExtVol": (12, 8, 9, "true", 50),
    }
    tip_x_count, tip_y_count, tip_spacing, can_mount, sort_number = ADAPTER_GEOMETRY[adapter_name]

    # full-plate tip block
    first_x_tip = 1
    first_y_tip = 1
    last_x_tip = tip_x_count
    last_y_tip = tip_y_count

    # build the <SelectedWellIndexes> block (empty element = full plate; the
    # element must always be present or FluentControl rejects the GenericCommand)
    if selected_wells:
        objects = "".join(
            f'<Object Type="System.Int32"><int>{int(w)}</int></Object>'
            for w in selected_wells
        )
        selected_well_indexes = f"<SelectedWellIndexes>{objects}</SelectedWellIndexes>\n                                "
    else:
        selected_well_indexes = "<SelectedWellIndexes />\n                                "

    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "mca384_mix.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format(
        labware = labware,
        volume = volume,
        liquid_class = liquid_class,
        cycles = cycles,
        adapter_plate = adapter_plate,
        adapter_name = adapter_name,
        can_mount = can_mount,
        sort_number = sort_number,
        tip_x_count = tip_x_count,
        tip_y_count = tip_y_count,
        tip_spacing = tip_spacing,
        first_x_tip = first_x_tip,
        first_y_tip = first_y_tip,
        last_x_tip = last_x_tip,
        last_y_tip = last_y_tip,
        selected_well_indexes = selected_well_indexes,
    )

    return xml_filled


def make_mca384_pick_up_tips_xml(
    labware: str,
    adapter_plate: str,
    blowout_airgap: int = 0,
    columns: int | None = None,
    rows: int | None = None,
) -> str:
    """Generate an MCA384 PickUpTips XML command (tips already on the worktable).

    Args:
        labware: Tip labware to pick up from (e.g. "MCA384_ 50ul Filtered[001]").
        adapter_plate: Mounted adapter (e.g. "384 Tips").
        blowout_airgap: Air gap volume (µL).
        columns: Number of columns to pick up (partial). None = full plate.
        rows: Number of rows to pick up (partial). None = full plate.

    Returns:
        XML string for the PickUpTips command.
    """

    # mapping adapter_plate to adapter_name:
    ADAPTER_LOOKUP = {
        "384 Tips Combo (Partial Tips)": "DiTi384.Combo",
        "384 Tips": "DiTi384",
        "96 MCA384 Tips": "DiTi96.Combo",
        "96 MCA96 Tips": "DiTi96",
        "EVA (Extended Volume)": "DiTi96.ExtVol"
    }
    adapter_name = ADAPTER_LOOKUP[adapter_plate]

    # mapping adapter → geometry (x_count, y_count, spacing, can_mount, sort_number)
    ADAPTER_GEOMETRY = {
        "DiTi384": (24, 16, 4.5, "false", 20),
        "DiTi384.Combo": (24, 16, 4.5, "false", 20),
        "DiTi96.Combo": (24, 16, 4.5, "true", 30),
        "DiTi96": (12, 8, 9, "true", 40),
        "DiTi96.ExtVol": (12, 8, 9, "true", 50),
    }
    tip_x_count, tip_y_count, tip_spacing, can_mount, sort_number = ADAPTER_GEOMETRY[adapter_name]

    # tip block (partial when columns/rows given, else full plate)
    first_x_tip = 1
    first_y_tip = 1
    last_x_tip = tip_x_count if columns is None else columns
    last_y_tip = tip_y_count if rows is None else rows
    columns = tip_x_count if columns is None else columns
    rows = tip_y_count if rows is None else rows

    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "mca384_pick_up_tips.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format(
        labware = labware,
        blowout_airgap = blowout_airgap,
        columns = columns,
        rows = rows,
        adapter_plate = adapter_plate,
        adapter_name = adapter_name,
        can_mount = can_mount,
        sort_number = sort_number,
        tip_x_count = tip_x_count,
        tip_y_count = tip_y_count,
        tip_spacing = tip_spacing,
        first_x_tip = first_x_tip,
        first_y_tip = first_y_tip,
        last_x_tip = last_x_tip,
        last_y_tip = last_y_tip,
    )

    return xml_filled


def make_mca384_set_tips_back_xml(
    labware: str,
    adapter_plate: str,
    back_mode: str = "BackToSource",
    columns: int | None = None,
    rows: int | None = None,
) -> str:
    """Generate an MCA384 SetTipsBack XML command.

    Args:
        labware: Labware associated with the tip return (source rack / waste).
        adapter_plate: Mounted adapter (e.g. "384 Tips").
        back_mode: Where tips are returned ("BackToSource" or "BackToPosition").
        columns: Number of columns. None = full plate.
        rows: Number of rows. None = full plate.

    Returns:
        XML string for the SetTipsBack command.
    """

    # mapping adapter_plate to adapter_name:
    ADAPTER_LOOKUP = {
        "384 Tips Combo (Partial Tips)": "DiTi384.Combo",
        "384 Tips": "DiTi384",
        "96 MCA384 Tips": "DiTi96.Combo",
        "96 MCA96 Tips": "DiTi96",
        "EVA (Extended Volume)": "DiTi96.ExtVol"
    }
    adapter_name = ADAPTER_LOOKUP[adapter_plate]

    # mapping adapter → geometry (x_count, y_count, spacing, can_mount, sort_number)
    ADAPTER_GEOMETRY = {
        "DiTi384": (24, 16, 4.5, "false", 20),
        "DiTi384.Combo": (24, 16, 4.5, "false", 20),
        "DiTi96.Combo": (24, 16, 4.5, "true", 30),
        "DiTi96": (12, 8, 9, "true", 40),
        "DiTi96.ExtVol": (12, 8, 9, "true", 50),
    }
    tip_x_count, tip_y_count, tip_spacing, can_mount, sort_number = ADAPTER_GEOMETRY[adapter_name]

    # tip block (partial when columns/rows given, else full plate)
    first_x_tip = 1
    first_y_tip = 1
    last_x_tip = tip_x_count if columns is None else columns
    last_y_tip = tip_y_count if rows is None else rows
    columns = tip_x_count if columns is None else columns
    rows = tip_y_count if rows is None else rows

    # Path to the XML file
    xml_path = Path(__file__).parent.parent / "xml_methods" / "mca384_set_tips_back.xml"

    # Read it in as a string
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_template = f.read()

    # replace variables
    xml_filled = xml_template.format(
        labware = labware,
        back_mode = back_mode,
        columns = columns,
        rows = rows,
        adapter_plate = adapter_plate,
        adapter_name = adapter_name,
        can_mount = can_mount,
        sort_number = sort_number,
        tip_x_count = tip_x_count,
        tip_y_count = tip_y_count,
        tip_spacing = tip_spacing,
        first_x_tip = first_x_tip,
        first_y_tip = first_y_tip,
        last_x_tip = last_x_tip,
        last_y_tip = last_y_tip,
    )

    return xml_filled


# ============================================================================
# RGA (GRIPPER) MOVEMENT COMMANDS
# ============================================================================

def make_rga_get_labware_xml(
    labware: str,
    grip_force: int = 5,
    grip_width: Optional[float] = None,
    device_alias: str = RGA_DEVICE_ALIAS
) -> str:
    """Generate RGA (gripper) get labware XML command.
    
    Args:
        labware: Labware name to pick up
        grip_force: Grip force (1-10 scale)
        grip_width: Grip width in mm (None = auto-detect from labware)
        device_alias: Device alias for RGA
    
    Returns:
        XML string for RGA get labware command
    """
    grip_width_element = f"<GripWidth>{grip_width}</GripWidth>" if grip_width else "<GripWidth></GripWidth>"
    
    return f'''<ScriptGroup>
    <Objects>
        <Object Type="Tecan.Core.Instrument.Devices.RGA.Scripting.RgaGetLabwareScriptCommandDataV1">
            <RgaGetLabwareScriptCommandDataV1>
                <GripForce>{grip_force}</GripForce>
                {grip_width_element}
                <Data Type="Tecan.Core.Instrument.Devices.RGA.Scripting.RgaScriptCommandDataV1">
                    <RgaScriptCommandDataV1>
                        <Data Type="Tecan.Core.Instrument.Helpers.Scripting.ScriptCommandCommonDataV1">
                            <ScriptCommandCommonDataV1>
                                <LabwareName>{labware}</LabwareName>
                                <Data Type="Tecan.Core.Instrument.Helpers.Scripting.DeviceAliasStatementBaseDataV1">
                                    <DeviceAliasStatementBaseDataV1>
                                        <Alias Type="Tecan.Core.Instrument.DeviceAlias.DeviceAlias">
                                            <DeviceAlias>{device_alias}</DeviceAlias>
                                        </Alias>
                                        <ID><AvailableID></AvailableID></ID>
                                        <Data Type="Tecan.Core.Scripting.Helpers.ScriptStatementBaseDataV1">
                                            <ScriptStatementBaseDataV1>
                                                <IsBreakpoint>False</IsBreakpoint>
                                                <IsDisabledForExecution>False</IsDisabledForExecution>
                                                <GroupLineNumber>0</GroupLineNumber>
                                                <LineNumber>1</LineNumber>
                                            </ScriptStatementBaseDataV1>
                                        </Data>
                                    </DeviceAliasStatementBaseDataV1>
                                </Data>
                            </ScriptCommandCommonDataV1>
                        </Data>
                    </RgaScriptCommandDataV1>
                </Data>
            </RgaGetLabwareScriptCommandDataV1>
        </Object>
    </Objects>
    <Name></Name>
    <IsBreakpoint>False</IsBreakpoint>
    <IsDisabledForExecution>False</IsDisabledForExecution>
    <LineNumber>0</LineNumber>
</ScriptGroup>'''


def make_rga_put_labware_xml(
    labware: str,
    target_location: str,
    device_alias: str = RGA_DEVICE_ALIAS
) -> str:
    """Generate RGA (gripper) put labware XML command.
    
    Args:
        labware: Labware name being held
        target_location: Target location to place labware
        device_alias: Device alias for RGA
    
    Returns:
        XML string for RGA put labware command
    """
    return f'''<ScriptGroup>
    <Objects>
        <Object Type="Tecan.Core.Instrument.Devices.RGA.Scripting.RgaPutLabwareScriptCommandDataV1">
            <RgaPutLabwareScriptCommandDataV1>
                <TargetLocation>{target_location}</TargetLocation>
                <Data Type="Tecan.Core.Instrument.Devices.RGA.Scripting.RgaScriptCommandDataV1">
                    <RgaScriptCommandDataV1>
                        <Data Type="Tecan.Core.Instrument.Helpers.Scripting.ScriptCommandCommonDataV1">
                            <ScriptCommandCommonDataV1>
                                <LabwareName>{labware}</LabwareName>
                                <Data Type="Tecan.Core.Instrument.Helpers.Scripting.DeviceAliasStatementBaseDataV1">
                                    <DeviceAliasStatementBaseDataV1>
                                        <Alias Type="Tecan.Core.Instrument.DeviceAlias.DeviceAlias">
                                            <DeviceAlias>{device_alias}</DeviceAlias>
                                        </Alias>
                                        <ID><AvailableID></AvailableID></ID>
                                        <Data Type="Tecan.Core.Scripting.Helpers.ScriptStatementBaseDataV1">
                                            <ScriptStatementBaseDataV1>
                                                <IsBreakpoint>False</IsBreakpoint>
                                                <IsDisabledForExecution>False</IsDisabledForExecution>
                                                <GroupLineNumber>0</GroupLineNumber>
                                                <LineNumber>1</LineNumber>
                                            </ScriptStatementBaseDataV1>
                                        </Data>
                                    </DeviceAliasStatementBaseDataV1>
                                </Data>
                            </ScriptCommandCommonDataV1>
                        </Data>
                    </RgaScriptCommandDataV1>
                </Data>
            </RgaPutLabwareScriptCommandDataV1>
        </Object>
    </Objects>
    <Name></Name>
    <IsBreakpoint>False</IsBreakpoint>
    <IsDisabledForExecution>False</IsDisabledForExecution>
    <LineNumber>0</LineNumber>
</ScriptGroup>'''


def make_rga_move_to_safe_position_xml(
    device_alias: str = RGA_DEVICE_ALIAS
) -> str:
    """Generate RGA (gripper) move to safe/home position XML command.
    
    Args:
        device_alias: Device alias for RGA
    
    Returns:
        XML string for RGA safe position command
    """
    return f'''<ScriptGroup>
    <Objects>
        <Object Type="Tecan.Core.Instrument.Devices.RGA.Scripting.RgaMoveToSafePositionScriptCommandDataV1">
            <RgaMoveToSafePositionScriptCommandDataV1>
                <Data Type="Tecan.Core.Instrument.Devices.RGA.Scripting.RgaScriptCommandDataV1">
                    <RgaScriptCommandDataV1>
                        <Data Type="Tecan.Core.Instrument.Helpers.Scripting.ScriptCommandCommonDataV1">
                            <ScriptCommandCommonDataV1>
                                <LabwareName></LabwareName>
                                <Data Type="Tecan.Core.Instrument.Helpers.Scripting.DeviceAliasStatementBaseDataV1">
                                    <DeviceAliasStatementBaseDataV1>
                                        <Alias Type="Tecan.Core.Instrument.DeviceAlias.DeviceAlias">
                                            <DeviceAlias>{device_alias}</DeviceAlias>
                                        </Alias>
                                        <ID><AvailableID></AvailableID></ID>
                                        <Data Type="Tecan.Core.Scripting.Helpers.ScriptStatementBaseDataV1">
                                            <ScriptStatementBaseDataV1>
                                                <IsBreakpoint>False</IsBreakpoint>
                                                <IsDisabledForExecution>False</IsDisabledForExecution>
                                                <GroupLineNumber>0</GroupLineNumber>
                                                <LineNumber>1</LineNumber>
                                            </ScriptStatementBaseDataV1>
                                        </Data>
                                    </DeviceAliasStatementBaseDataV1>
                                </Data>
                            </ScriptCommandCommonDataV1>
                        </Data>
                    </RgaScriptCommandDataV1>
                </Data>
            </RgaMoveToSafePositionScriptCommandDataV1>
        </Object>
    </Objects>
    <Name></Name>
    <IsBreakpoint>False</IsBreakpoint>
    <IsDisabledForExecution>False</IsDisabledForExecution>
    <LineNumber>0</LineNumber>
</ScriptGroup>'''
