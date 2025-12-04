
"""
MASTER FIX SCRIPT - MineGuard-3D Enhanced
This script automatically fixes database paths in ALL page files
Run this once to fix all database connection issues!
"""

import os
from pathlib import Path

# Define the correct database path code
CORRECT_DB_CODE = """
# Database setup - FIXED PATH
DATABASE_PATH = project_root / 'database' / 'mineguard.db'
DATABASE_URL = f'sqlite:///{DATABASE_PATH}'
"""

# Files that need fixing
FILES_TO_FIX = [
    'pages/2_Register.py',
    'pages/3_Admin_Dashboard.py',
    'pages/4_User_Dashboard.py',
    'pages/8_Multi_Mine_View.py',
]

def fix_database_path_in_file(filepath):
    """Fix database path in a single file"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        # Find and replace database path patterns
        patterns_to_replace = [
            ('DATABASE_PATH = project_root / \'mineguard.db\'',
             'DATABASE_PATH = project_root / \'database\' / \'mineguard.db\''),
            ('DATABASE_PATH = Path(__file__).parent.parent / \'mineguard.db\'',
             'DATABASE_PATH = Path(__file__).parent.parent / \'database\' / \'mineguard.db\''),
            ('DATABASE_PATH = project_root / "mineguard.db"',
             'DATABASE_PATH = project_root / "database" / "mineguard.db"'),
        ]

        modified = False
        for old, new in patterns_to_replace:
            if old in content:
                content = content.replace(old, new)
                modified = True
                print(f"  ✓ Fixed database path in {filepath}")

        if modified:
            # Backup original
            backup_path = filepath + '.backup'
            with open(backup_path, 'w', encoding='utf-8') as f:
                f.write(content)

            # Write fixed content
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)

            return True
        else:
            print(f"  - No changes needed in {filepath}")
            return False

    except Exception as e:
        print(f"  ✗ Error fixing {filepath}: {e}")
        return False

def main():
    """Main fix function"""
    print("="*70)
    print("   🔧 MINEGUARD-3D DATABASE PATH FIXER")
    print("="*70)
    print()
    print("This script will fix database paths in all page files...")
    print()

    # Check if we're in the correct directory
    if not os.path.exists('pages'):
        print("❌ ERROR: 'pages' folder not found!")
        print("   Please run this script from D:\\mine folder")
        return

    if not os.path.exists('database/mineguard.db'):
        print("❌ ERROR: Database file not found!")
        print("   Expected: database/mineguard.db")
        return

    print("✓ Found pages folder")
    print("✓ Found database file")
    print()
    print("Fixing files...")
    print()

    fixed_count = 0
    for filepath in FILES_TO_FIX:
        if os.path.exists(filepath):
            if fix_database_path_in_file(filepath):
                fixed_count += 1
        else:
            print(f"  ⚠ File not found: {filepath}")

    print()
    print("="*70)
    print(f"   ✅ FIXED {fixed_count} FILES!")
    print("="*70)
    print()
    print("Next steps:")
    print("1. Restart your Streamlit app (Ctrl+C then run again)")
    print("2. Refresh browser (F5)")
    print("3. Try logging in and accessing all pages")
    print()
    print("All pages should now work! 🎉")

if __name__ == "__main__":
    main()
