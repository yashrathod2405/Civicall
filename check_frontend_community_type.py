#!/usr/bin/env python
import os
import re
import json

def scan_js_files(directory, pattern):
    """Scan JavaScript files for a specific pattern"""
    results = []
    
    for root, _, files in os.walk(directory):
        for file in files:
            if file.endswith('.js'):
                file_path = os.path.join(root, file)
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    try:
                        content = f.read()
                        matches = pattern.finditer(content)
                        
                        for match in matches:
                            line_number = content[:match.start()].count('\n') + 1
                            context_start = max(0, match.start() - 100)
                            context_end = min(len(content), match.end() + 100)
                            context = content[context_start:context_end]
                            
                            results.append({
                                'file': file_path,
                                'line': line_number,
                                'match': match.group(),
                                'context': context
                            })
                    except Exception as e:
                        print(f"Error reading {file_path}: {e}")
    
    return results

def check_community_type_values():
    """Check for community_type values in frontend code"""
    frontend_dir = os.path.join(os.path.dirname(__file__), 'frontend', 'src')
    
    # Pattern to find community_type assignments
    community_type_pattern = re.compile(r'community_type["\']?\s*[:=]\s*["\']([^"\']*)["\']')
    
    print("\n=== Scanning Frontend Code for Community Type Values ===")
    results = scan_js_files(frontend_dir, community_type_pattern)
    
    if results:
        print(f"Found {len(results)} instances of community_type assignments:")
        for i, result in enumerate(results, 1):
            print(f"\n{i}. File: {result['file']}")
            print(f"   Line: {result['line']}")
            print(f"   Match: {result['match']}")
            print(f"   Context: \n{result['context']}\n")
            
            # Check if the value is valid
            match = community_type_pattern.search(result['match'])
            if match:
                value = match.group(1)
                if value not in ['public', 'private']:
                    print(f"   ❌ INVALID VALUE: '{value}' is not a valid community_type!")
                    print(f"      Valid values are: 'public', 'private'")
                else:
                    print(f"   ✅ Valid value: '{value}'")
    else:
        print("No community_type assignments found in frontend code.")

def check_form_options():
    """Check for community type options in dropdown/select components"""
    frontend_dir = os.path.join(os.path.dirname(__file__), 'frontend', 'src')
    
    # Pattern to find arrays or objects that might contain community type options
    options_pattern = re.compile(r'(communityTypes?|community_types?|typeOptions|type_options|options)\s*[=:]\s*([\[\{])[^\]\}]*(residential|apartment|gated|public|private)[^\]\}]*([\]\}])')
    
    print("\n=== Scanning Frontend Code for Community Type Options ===")
    results = scan_js_files(frontend_dir, options_pattern)
    
    if results:
        print(f"Found {len(results)} potential community type option definitions:")
        for i, result in enumerate(results, 1):
            print(f"\n{i}. File: {result['file']}")
            print(f"   Line: {result['line']}")
            print(f"   Match: {result['match']}")
            print(f"   Context: \n{result['context']}\n")
    else:
        print("No community type option definitions found in frontend code.")

def main():
    print("=== COMMUNITY TYPE VALIDATION CHECK ===")
    print("Valid community_type values in backend: 'public', 'private'")
    
    check_community_type_values()
    check_form_options()
    
    print("\n=== RECOMMENDATIONS ===")
    print("1. Ensure all community_type values in frontend code use only 'public' or 'private'")
    print("2. Update any dropdown/select options to only include valid choices")
    print("3. Add frontend validation to prevent submission of invalid community types")

if __name__ == "__main__":
    main()