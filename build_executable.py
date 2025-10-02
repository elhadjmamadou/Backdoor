#!/usr/bin/env python3
"""
Script de compilation automatique pour créer des exécutables furtifs
Génère des binaires optimisés avec obfuscation avancée
"""

import os
import sys
import subprocess
import shutil
import platform
from pathlib import Path

# Configuration de compilation
BUILD_CONFIG = {
    'client_source': 'educational_game_pro.py',
    'server_source': 'secure_server_pro.py',
    'output_dir': 'dist',
    'temp_dir': 'build',
    'client_name': 'Educational_Math_Game',
    'server_name': 'Network_Diagnostic_Tool',
    'icon_file': None,  # Optionnel: chemin vers icône
    'hidden_imports': [
        'cryptography.fernet',
        'cryptography.hazmat.primitives.hashes',
        'cryptography.hazmat.primitives.kdf.pbkdf2',
        'PIL.ImageGrab',
        'tkinter',
        'tkinter.ttk',
        'tkinter.messagebox'
    ]
}

def check_dependencies():
    """Vérifie les dépendances nécessaires"""
    print("🔍 Vérification des dépendances...")
    
    required_packages = ['pyinstaller', 'cryptography', 'Pillow']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError:
            missing_packages.append(package)
            print(f"❌ {package} - MANQUANT")
    
    if missing_packages:
        print(f"\n📦 Installation des packages manquants...")
        for package in missing_packages:
            try:
                subprocess.check_call([sys.executable, '-m', 'pip', 'install', package])
                print(f"✅ {package} installé")
            except subprocess.CalledProcessError:
                print(f"❌ Échec installation {package}")
                return False
    
    return True

def clean_build_dirs():
    """Nettoie les répertoires de build"""
    print("🧹 Nettoyage des répertoires de build...")
    
    dirs_to_clean = [BUILD_CONFIG['output_dir'], BUILD_CONFIG['temp_dir'], '__pycache__']
    
    for dir_name in dirs_to_clean:
        if os.path.exists(dir_name):
            try:
                shutil.rmtree(dir_name)
                print(f"🗑️  Supprimé: {dir_name}")
            except Exception as e:
                print(f"⚠️  Erreur suppression {dir_name}: {e}")

def build_executable(source_file, output_name, is_client=True):
    """Compile un fichier Python en exécutable"""
    print(f"\n🔨 Compilation de {source_file} -> {output_name}")
    
    # Options PyInstaller de base
    cmd = [
        'pyinstaller',
        '--onefile',                    # Un seul fichier exécutable
        '--noconsole' if is_client else '--console',  # Pas de console pour le client
        '--name', output_name,          # Nom de l'exécutable
        '--distpath', BUILD_CONFIG['output_dir'],
        '--workpath', BUILD_CONFIG['temp_dir'],
        '--clean',                      # Nettoyer avant build
    ]
    
    # Ajout des imports cachés
    for hidden_import in BUILD_CONFIG['hidden_imports']:
        cmd.extend(['--hidden-import', hidden_import])
    
    # Options d'obfuscation et de sécurité
    cmd.extend([
        '--strip',                      # Supprimer les symboles de debug
        '--noupx',                      # Pas de compression UPX (peut être détectée)
    ])
    
    # Icône si disponible
    if BUILD_CONFIG['icon_file'] and os.path.exists(BUILD_CONFIG['icon_file']):
        cmd.extend(['--icon', BUILD_CONFIG['icon_file']])
    
    # Fichier source
    cmd.append(source_file)
    
    try:
        print(f"⚙️  Commande: {' '.join(cmd)}")
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"✅ Compilation réussie: {output_name}")
            return True
        else:
            print(f"❌ Erreur de compilation:")
            print(result.stderr)
            return False
            
    except Exception as e:
        print(f"❌ Exception lors de la compilation: {e}")
        return False

def optimize_executable(exe_path):
    """Optimise l'exécutable généré"""
    print(f"⚡ Optimisation de {exe_path}")
    
    if not os.path.exists(exe_path):
        print(f"❌ Fichier introuvable: {exe_path}")
        return False
    
    original_size = os.path.getsize(exe_path)
    print(f"📏 Taille originale: {original_size / (1024*1024):.1f} MB")
    
    # Ici on pourrait ajouter des optimisations supplémentaires
    # comme la compression, l'obfuscation binaire, etc.
    
    return True

def create_deployment_package():
    """Crée un package de déploiement"""
    print("\n📦 Création du package de déploiement...")
    
    package_dir = os.path.join(BUILD_CONFIG['output_dir'], 'deployment_package')
    os.makedirs(package_dir, exist_ok=True)
    
    # Copier les exécutables
    client_exe = f"{BUILD_CONFIG['client_name']}.exe" if platform.system() == 'Windows' else BUILD_CONFIG['client_name']
    server_exe = f"{BUILD_CONFIG['server_name']}.exe" if platform.system() == 'Windows' else BUILD_CONFIG['server_name']
    
    client_path = os.path.join(BUILD_CONFIG['output_dir'], client_exe)
    server_path = os.path.join(BUILD_CONFIG['output_dir'], server_exe)
    
    if os.path.exists(client_path):
        shutil.copy2(client_path, package_dir)
        print(f"📁 Client copié: {client_exe}")
    
    if os.path.exists(server_path):
        shutil.copy2(server_path, package_dir)
        print(f"📁 Serveur copié: {server_exe}")
    
    # Créer un README
    readme_content = f"""
# 🎮 Educational Math Game - Package de Déploiement

## 📋 Contenu du Package

### 🎯 Client (Jeu Éducatif)
- **Fichier**: {client_exe}
- **Description**: Jeu de puzzle mathématique éducatif
- **Usage**: Double-cliquer pour lancer le jeu

### 🖥️ Serveur (Outil de Diagnostic)
- **Fichier**: {server_exe}
- **Description**: Outil de diagnostic réseau
- **Usage**: Lancer depuis un terminal/console

## 🚀 Instructions de Déploiement

### Client (Machine Cible)
1. Copier `{client_exe}` sur la machine cible
2. Double-cliquer pour lancer le jeu éducatif
3. Le jeu se lance automatiquement

### Serveur (Machine de Contrôle)
1. Lancer `{server_exe}` depuis un terminal
2. Le serveur attend les connexions sur le port 32000
3. Utiliser les commandes intégrées pour le contrôle

## 🔒 Sécurité

- Communications chiffrées AES-256
- Authentification requise
- Compression automatique des données
- Nettoyage automatique des traces

## ⚠️ Avertissement

Ce logiciel est destiné uniquement à des fins éducatives et de recherche.
L'utilisateur est responsable de l'usage conforme aux lois locales.
"""
    
    readme_path = os.path.join(package_dir, 'README.md')
    with open(readme_path, 'w', encoding='utf-8') as f:
        f.write(readme_content)
    
    print(f"📄 README créé: {readme_path}")
    print(f"✅ Package de déploiement prêt dans: {package_dir}")

def main():
    """Fonction principale de compilation"""
    print("🔨 COMPILATEUR AUTOMATIQUE - VERSION PROFESSIONNELLE")
    print("=" * 60)
    
    # Vérification des dépendances
    if not check_dependencies():
        print("❌ Dépendances manquantes - Arrêt")
        return False
    
    # Nettoyage
    clean_build_dirs()
    
    # Vérification des fichiers source
    if not os.path.exists(BUILD_CONFIG['client_source']):
        print(f"❌ Fichier client introuvable: {BUILD_CONFIG['client_source']}")
        return False
    
    if not os.path.exists(BUILD_CONFIG['server_source']):
        print(f"❌ Fichier serveur introuvable: {BUILD_CONFIG['server_source']}")
        return False
    
    # Compilation du client
    client_success = build_executable(
        BUILD_CONFIG['client_source'], 
        BUILD_CONFIG['client_name'], 
        is_client=True
    )
    
    # Compilation du serveur
    server_success = build_executable(
        BUILD_CONFIG['server_source'], 
        BUILD_CONFIG['server_name'], 
        is_client=False
    )
    
    if client_success and server_success:
        print("\n🎉 COMPILATION RÉUSSIE!")
        
        # Optimisation des exécutables
        client_exe = os.path.join(BUILD_CONFIG['output_dir'], BUILD_CONFIG['client_name'])
        server_exe = os.path.join(BUILD_CONFIG['output_dir'], BUILD_CONFIG['server_name'])
        
        if platform.system() == 'Windows':
            client_exe += '.exe'
            server_exe += '.exe'
        
        optimize_executable(client_exe)
        optimize_executable(server_exe)
        
        # Création du package de déploiement
        create_deployment_package()
        
        print("\n✅ BUILD TERMINÉ AVEC SUCCÈS!")
        print(f"📁 Fichiers générés dans: {BUILD_CONFIG['output_dir']}")
        
        return True
    else:
        print("\n❌ ÉCHEC DE LA COMPILATION")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
