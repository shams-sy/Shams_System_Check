import shutil
import json
import sys
import os

def get_disk_space_info(drive='D:'):
    """
    Get disk space information for the specified drive
    Returns a dictionary with drive, total, used, and free space in GB
    """
    try:
        # Ensure the drive path ends with a backslash
        if not drive.endswith(':\\') and not drive.endswith(':'):
            drive += '\\'
        elif drive.endswith(':'):
            drive += '\\'
        
        # Get disk usage statistics
        total, used, free = shutil.disk_usage(drive)
        
        # Convert bytes to gigabytes
        total_gb = total / (1024**3)
        used_gb = used / (1024**3)
        free_gb = free / (1024**3)
        
        # Prepare result
        result = {
            'drive': drive,
            'total_gb': total_gb,
            'used_gb': used_gb,
            'free_gb': free_gb
        }
        
        return result
        
    except FileNotFoundError:
        print(json.dumps({'error': f'Drive {drive} not found'}), file=sys.stderr)
        sys.exit(1)
    except PermissionError:
        print(json.dumps({'error': f'Permission denied accessing drive {drive}'}), file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(json.dumps({'error': f'Error getting disk space: {str(e)}'}), file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    # Get disk space information for drive D
    disk_info = get_disk_space_info('D:')
    
    # Output as JSON for the Node.js server to parse
    print(json.dumps(disk_info))