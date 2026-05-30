from cx_Freeze import setup, Executable

executables = [Executable("subConv.py", target_name="subConv.exe")]

options = {
    'build_exe': {
        'packages': ['pathlib', 're'],  # Assurez-vous que ces paquets sont nécessaires
        'include_files': [],  # Fichiers supplémentaires à inclure si nécessaire
    },
}

setup(
    name="subConv",
    version="1.0",
    description="Convert subtitle files: lrc file to srt",
    options=options,
    executables=executables,
)
