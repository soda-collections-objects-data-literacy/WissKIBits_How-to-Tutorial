#!/usr/bin/env python3
"""
Script to combine Liascript (Markdown) files per module and language.

This script:
1. Uses predefined file order from TOC files
2. Combines files for each module-language group into a single output file
3. Puts output files in 'generated_combined/' directory
4. Preserves the metadata from the first file in each group (in HTML comment format)
5. Uses unit names as section headings
6. Adjusts heading levels to maintain hierarchy
7. Adapts relative asset paths to point to original module directories

Usage:
    python combine_modules.py

Output files:
    - generated_combined/WissKIBits_Modul[1|2|3]_combined_[en|de].md
"""

import os
import re
from pathlib import Path
from collections import defaultdict

# Configuration - File order and module names based on TOC files
# (WissKIBits-Inhaltsverzeichnis_de.md and WissKIBits-Table-of-Contents_en.md)
MODULE_CONFIG = {
    1: {
        'name': {
            'de': 'Von der Sammlung über Modellierentscheidungen zum Diagramm – verstehen und erklären',
            'en': 'From Collection to Modelling Decisions to Diagram – Understand and Explain'
        },
        'files': {
            'de': [
                'M1E00_Ablauf-Zielsetzung.md',
                'M1E0A_Mindmap_Objekt.md',
                'M1E1_Grundbegriffe-konzeptuelle-Wissensmodellierung.md',
                'M1E2_Grundlagen-Ontologien.md',
                'M1E3_Einführung-CIDOCCRM.md',
                'M1E4_FAIR-WissKI.md',
                'M1EÜ_Anwendungsbeispiel_Objekt.md',
            ],
            'en': [
                'M1U00_Structure-Objective_en.md',
                'M1U0A_Mindmap_Object_en.md',
                'M1U1_Basics-Conceptual-Modelling_en.md',
                'M1U2_Fundamentals-Ontology_en.md',
                'M1U3_Introduction-CIDOCCRM_en.md',
                'M1U4_FAIR-Compliance-WissKI_en.md',
                'M1UE_Application-Example-Object_en.md',
            ],
        },
    },
    2: {
        'name': {
            'de': 'Modellieren mit CIDOC CRM – verstehen und anwenden',
            'en': 'Modelling with CIDOC CRM – Understand and Apply'
        },
        'files': {
            'de': [
                'M2E00_Ablauf-Zielsetzung.md',
                'M2E0A_Protege-einrichten.md',
                'M2E1_Methoden-Workflows.md',
                'M2E2_Protege.md',
                'M2EÜ_Modellieren-CIDOCCRM.md',
            ],
            'en': [
                'M2U00_Structure-Objective_en.md',
                'M2U0A_Setup-Protege_en.md',
                'M2U1_Methods-Workflows_en.md',
                'M2U2_Protege_en.md',
                'M2UE_Modelling-CIDOCCRM_en.md',
            ],
        },
    },
    3: {
        'name': {
            'de': 'Vom Diagramm zu Pfaden – erläutern und anwenden',
            'en': 'From Diagram to Paths – Explain and Apply'
        },
        'files': {
            'de': [
                'M3E0_Ablauf-Zielsetzung.md',
                'M3EÜ1_Domänenontologie-Diagramm.md',
                'M3EÜ2_Drawio-to-WissKI-Paths.md',
            ],
            'en': [
                'M3E0_Workflow-Objectives.md',
                'M3UE1_Domain-Ontologie-Diagram_en.md',
                'M3UE2_Drawio-to-WissKI-Paths_en.md',
            ],
        },
    },
}


def extract_metadata(content):
    """
    Extract HTML comment metadata from Liascript markdown content.
    Returns tuple of (metadata_str, body_content)
    """
    match = re.match(r'^<!--\s*\n\n(.*?)\n\n-->', content, re.DOTALL)
    if match:
        return match.group(1), content[match.end():]
    
    match = re.match(r'^<!--\s*(.*?)\s*-->', content, re.DOTALL)
    if match:
        return match.group(1), content[match.end():]
    
    return None, content


def parse_metadata(metadata_str):
    """Parse metadata string into a dictionary."""
    if not metadata_str:
        return {}
    
    result = {}
    for line in metadata_str.split('\n'):
        line = line.strip()
        if ':' in line and line and not line.startswith('---'):
            key, value = line.split(':', 1)
            key = key.strip()
            value = value.strip()
            if key in result:
                existing = result[key]
                if isinstance(existing, list):
                    existing.append(value)
                else:
                    result[key] = [existing, value]
            else:
                result[key] = value
    return result


def update_metadata(metadata_dict, module_num, language):
    """Update metadata for combined file."""
    # Get module name from config
    module_name = MODULE_CONFIG.get(module_num, {}).get('name', {}).get(language, f'Module {module_num}')
    metadata_dict['module'] = module_name
    
    metadata_dict['unit'] = f'Combined Module {module_num}'
    
    return metadata_dict


def format_metadata(metadata_dict):
    """Format dictionary as HTML comment metadata string."""
    lines = []
    for key, value in metadata_dict.items():
        if isinstance(value, list):
            for v in value:
                lines.append(f"{key}: {v}")
        else:
            lines.append(f"{key}: {value}")
    
    formatted_lines = []
    for line in lines:
        formatted_lines.append(line)
        if line.startswith('comment:') or line.startswith('description:'):
            formatted_lines.append('')
    
    return "\n\n".join(formatted_lines)


def adjust_headings(content, level_increase=1):
    """
    Increase heading levels by adding # prefixes.
    
    Args:
        content: The markdown content
        level_increase: Number of levels to increase (default 1)
    
    Returns:
        Content with adjusted heading levels
    """
    lines = content.split('\n')
    adjusted_lines = []
    
    for line in lines:
        match = re.match(r'^(#{1,6})\s*(.*)', line)
        if match:
            hashes = match.group(1)
            text = match.group(2)
            new_hashes = min(len(hashes) + level_increase, 6)
            adjusted_lines.append(f"{'#' * new_hashes} {text}")
        else:
            adjusted_lines.append(line)
    
    return '\n'.join(adjusted_lines)


def adapt_asset_paths(content, module_dir_name, current_file_path=None):
    """
    Adapt relative asset paths in the content.
    
    When files are combined and moved to generated_combined/, relative paths
    to assets need to be updated to point to the original module directories.
    
    Args:
        content: The markdown content
        module_dir_name: The module directory name (e.g., 'WissKIBits_Modul1')
        current_file_path: Optional path to the current file for more precise path calculation
    
    Returns:
        Content with adapted asset paths
    """
    # Replace relative paths like ../assets/ with ../{module_dir}/assets/
    content = re.sub(
        r'\.\./assets/',
        f'../{module_dir_name}/assets/',
        content
    )
    
    # Also handle paths in parentheses like (assets/ -> ({module_dir}/assets/
    content = re.sub(
        r'\(assets/',
        f'({module_dir_name}/assets/',
        content
    )
    
    return content


def remove_liascript_links(content, filename_to_unit=None):
    """
    Remove all liascript.github.io links from the content.
    
    For TOC tables, replace them with internal anchor links to the unit heading.
    For other links, just remove the URL and keep the text.
    
    Args:
        content: The markdown content
        filename_to_unit: Optional dict mapping filenames to unit names for TOC link replacement
    
    Returns:
        Content with liascript links removed or replaced
    """
    # Pattern for liascript links (handles URL-encoded characters)
    liascript_base = r'https://liascript\.github\.io/course/\?https://raw\.githubusercontent\.com/soda-collections-objects-data-literacy/WissKIBits_How-to-Tutorial'
    
    # We'll process line by line to identify TOC tables
    lines = content.split('\n')
    new_lines = []
    in_toc_table = False
    
    for line in lines:
        # Check if we're entering a TOC table (line contains | and has unit identifiers)
        if re.search(r'\|\s*(Einheit|Unit|M\d+[EU][A-Z0-9Üü]*)', line) or \
           re.search(r'Ablauf des Moduls|Structure of this Module|Lernweg im Modul|Learning Path', line):
            in_toc_table = True
        
        # Check if we're exiting a TOC table (empty line or non-table line after being in a table)
        if in_toc_table and not line.strip().startswith('|') and line.strip() != '' and not re.search(r'\|\s*---', line):
            in_toc_table = False
        
        # Process the line
        if in_toc_table and '[' in line and '](' in line:
            # This is a link in a TOC table
            # Extract the URL and link text
            def replace_toc_link(match):
                link_text = match.group(1)
                url = match.group(2)
                
                # Try to extract filename from URL (with .md extension)
                filename_match = re.search(r'/([^/]+\.md)', url)
                if filename_match and filename_to_unit:
                    filename = filename_match.group(1)
                    unit_name = filename_to_unit.get(filename, link_text)
                    # Use unit name for anchor
                    anchor = unit_name.lower()
                    anchor = anchor.replace(' ', '-')
                    # Replace accented characters
                    anchor = anchor.replace('ä', 'a').replace('ö', 'o').replace('ü', 'u')
                    anchor = anchor.replace('é', 'e').replace('è', 'e').replace('ê', 'e')
                    anchor = anchor.replace('à', 'a').replace('â', 'a')
                    anchor = anchor.replace('ß', 'ss')
                    anchor = anchor.replace('ç', 'c')
                    # Remove other special characters that might cause issues
                    anchor = re.sub(r'[^\w\-]', '', anchor)
                    return f'[{link_text}](#{anchor})'
                else:
                    # Fallback: use link text for anchor
                    anchor = link_text.lower()
                    anchor = anchor.replace(' ', '-')
                    # Replace accented characters
                    anchor = anchor.replace('ä', 'a').replace('ö', 'o').replace('ü', 'u')
                    anchor = anchor.replace('é', 'e').replace('è', 'e').replace('ê', 'e')
                    anchor = anchor.replace('à', 'a').replace('â', 'a')
                    anchor = anchor.replace('ß', 'ss')
                    anchor = anchor.replace('ç', 'c')
                    # Remove other special characters that might cause issues
                    anchor = re.sub(r'[^\w\-]', '', anchor)
                    return f'[{link_text}](#{anchor})'
            
            line = re.sub(
                rf'\[([^\]]+)\]\(([^\)]*{liascript_base}[^\)]*)\)',
                replace_toc_link,
                line
            )
        
        # Remove all other liascript links (not in TOC tables)
        line = re.sub(
            rf'\[([^\]]+)\]\([^\)]*{liascript_base}[^\)]*\)',
            r'\1',  # Keep just the link text
            line
        )
        
        new_lines.append(line)
    
    return '\n'.join(new_lines)


def get_files_for_module(module_num, language, base_dir):
    """
    Get the list of files for a module and language in the correct order.
    
    Args:
        module_num: The module number (1, 2, or 3)
        language: The language code ('de' or 'en')
        base_dir: The base directory
    
    Returns:
        List of Path objects in the correct order
    """
    module_dir = base_dir / f"WissKIBits_Modul{module_num}"
    lang_dir = module_dir / language
    
    file_list = []
    if lang_dir.exists():
        ordered_filenames = MODULE_CONFIG.get(module_num, {}).get('files', {}).get(language, [])
        for filename in ordered_filenames:
            filepath = lang_dir / filename
            if filepath.exists():
                # Skip bibliography files
                if "Bibliography" in filename or "bibliography" in filename:
                    continue
                file_list.append(filepath)
    
    return file_list


def combine_files_for_module(module_num, language, file_list, module_dir_name):
    """
    Combine all files for a specific module and language.
    
    Args:
        module_num: The module number
        language: The language code ('de' or 'en')
        file_list: List of Path objects for the files to combine
        module_dir_name: The module directory name (e.g., 'WissKIBits_Modul1')
    
    Returns:
        Tuple of (combined_content, metadata_dict)
    """
    if not file_list:
        return "", {}
    
    # Build mapping of filenames to unit names for TOC link replacement
    filename_to_unit = {}
    for md_file in file_list:
        content = md_file.read_text(encoding='utf-8')
        metadata_str_temp, _ = extract_metadata(content)
        if metadata_str_temp:
            metadata_dict_temp = parse_metadata(metadata_str_temp)
            unit_name = metadata_dict_temp.get('unit', "")
            filename_to_unit[md_file.name] = unit_name
    
    # Use metadata from the first file
    first_file = file_list[0]
    first_content = first_file.read_text(encoding='utf-8')
    metadata_str, first_body = extract_metadata(first_content)
    
    # Remove liascript links and adapt asset paths in the first file
    first_body = remove_liascript_links(first_body, filename_to_unit)
    first_body = adapt_asset_paths(first_body, module_dir_name, first_file)
    
    if metadata_str:
        metadata_dict = parse_metadata(metadata_str)
    else:
        metadata_dict = {}
    
    # Update metadata for combined file
    metadata_dict = update_metadata(metadata_dict, module_num, language)
    
    # Start with the first file's body content
    combined_content = first_body.lstrip()
    
    # Add content from other files
    for md_file in file_list[1:]:
        content = md_file.read_text(encoding='utf-8')
        # Extract metadata from subsequent files to get unit name
        file_metadata_str, body = extract_metadata(content)
        
        # Remove liascript links and adapt asset paths in this file
        body = remove_liascript_links(body, filename_to_unit)
        body = adapt_asset_paths(body, module_dir_name, md_file)
        
        # Get unit name from this file's metadata
        unit_name = ""
        if file_metadata_str:
            file_metadata_dict = parse_metadata(file_metadata_str)
            unit_name = file_metadata_dict.get('unit', "")
        
        # Adjust headings in subsequent files
        adjusted_body = adjust_headings(body, level_increase=1)
        
        # Replace the main title with the unit name
        if unit_name and adjusted_body:
            lines = adjusted_body.split('\n')
            new_lines = []
            title_replaced = False
            for line in lines:
                if not title_replaced and re.match(r'^#+\s', line):
                    # Replace this heading with the unit name at the same level
                    hash_count = len(line) - len(line.lstrip('#'))
                    new_lines.append(f"{'#' * hash_count} {unit_name}")
                    title_replaced = True
                else:
                    new_lines.append(line)
            adjusted_body = '\n'.join(new_lines)
        
        # Add separator and adjusted content
        combined_content += "\n\n---\n\n" + adjusted_body.lstrip()
    
    return combined_content, metadata_dict


def main():
    print("Starting module combination...")
    
    # Determine base directory from script location
    base_dir = Path(__file__).parent
    output_dir = base_dir / "generated_combined"
    
    # Create output directory if it doesn't exist
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Process each module and language
    output_files = []
    for module_num in [1, 2, 3]:
        for language in ['de', 'en']:
            module_dir_name = f"WissKIBits_Modul{module_num}"
            file_list = get_files_for_module(module_num, language, base_dir)
            
            if not file_list:
                print(f"No files found for Module {module_num}, Language {language}")
                continue
            
            print(f"\nProcessing Module {module_num}, Language {language} ({len(file_list)} files)...")
            
            # Combine files
            combined_content, metadata_dict = combine_files_for_module(
                module_num, language, file_list, module_dir_name
            )
            
            if not combined_content:
                print(f"  No content for Module {module_num}, {language}")
                continue
            
            # Format metadata
            metadata_str = format_metadata(metadata_dict)
            
            # Create final content with metadata
            final_content = f"<!--\n\n{metadata_str}\n\n--->\n\n{combined_content}"
            
            # Create output filename
            lang_suffix = '_de' if language == 'de' else '_en'
            output_filename = f"WissKIBits_Modul{module_num}_combined{lang_suffix}.md"
            output_path = output_dir / output_filename
            
            # Write output file
            output_path.write_text(final_content, encoding='utf-8')
            output_files.append(output_path)
            
            print(f"  Created: {output_path} ({len(final_content)} bytes)")
    
    print(f"\n\nDone! Created {len(output_files)} combined module files in '{output_dir}':")
    for path in output_files:
        print(f"  - {path.name}")


if __name__ == "__main__":
    main()
