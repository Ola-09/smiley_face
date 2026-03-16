import PyInstaller.__main__

args = [
    'run_all.py',
    '--onefile',
    '--noconsole',
    '--name', 'SmileyFaceAgent',
    '--add-data', 'payloads;payloads',
    '--collect-all', 'requests',
    '--collect-all', 'psutil',
    '--collect-all', 'urllib3',
    '--collect-all', 'charset_normalizer',
    '--collect-all', 'idna',
    '--hidden-import', 'payloads.core_utils',
    '--hidden-import', 'payloads.killswitch',
    '--hidden-import', 'payloads.wifi_stealer',
    '--hidden-import', 'payloads.adware_injector',
    '--hidden-import', 'payloads.slowdown_bomb',
    '--hidden-import', 'payloads.launcher',
    '--icon', 'NONE',
]

PyInstaller.__main__.run(args)
