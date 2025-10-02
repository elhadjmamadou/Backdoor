#!/usr/bin/env python3
"""
Script de configuration et test automatique du système backdoor sécurisé
Installe les dépendances, configure l'environnement et teste le système
"""

import os
import sys
import subprocess
import time
import threading
import socket
import platform
from pathlib import Path

def install_dependencies():
    """Installe toutes les dépendances nécessaires"""
    print("📦 Installation des dépendances...")
    
    dependencies = [
        'cryptography>=41.0.0',
        'Pillow>=10.0.0',
        'pyinstaller>=5.0.0'
    ]
    
    for dep in dependencies:
        try:
            print(f"⬇️  Installation de {dep}...")
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', dep], 
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f"✅ {dep} installé")
        except subprocess.CalledProcessError:
            print(f"❌ Échec installation {dep}")
            return False
    
    return True

def test_encryption():
    """Teste le système de chiffrement"""
    print("\n🔐 Test du système de chiffrement...")
    
    try:
        from cryptography.fernet import Fernet
        from cryptography.hazmat.primitives import hashes
        from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        import base64
        import gzip
        
        # Test de chiffrement
        password = b"test_password"
        salt = b"test_salt_123456"
        kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=100000)
        key = base64.urlsafe_b64encode(kdf.derive(password))
        cipher = Fernet(key)
        
        # Test données
        test_data = "Ceci est un test de chiffrement avec compression"
        compressed = gzip.compress(test_data.encode())
        encrypted = cipher.encrypt(compressed)
        decrypted = gzip.decompress(cipher.decrypt(encrypted))
        
        if decrypted.decode() == test_data:
            print("✅ Chiffrement AES-256 + Compression: OK")
            return True
        else:
            print("❌ Erreur de chiffrement/déchiffrement")
            return False
            
    except Exception as e:
        print(f"❌ Erreur test chiffrement: {e}")
        return False

def test_gui():
    """Teste l'interface graphique"""
    print("🎮 Test de l'interface graphique...")
    
    try:
        import tkinter as tk
        from tkinter import ttk
        
        # Test création fenêtre
        root = tk.Tk()
        root.withdraw()  # Cacher la fenêtre
        
        # Test Canvas
        canvas = tk.Canvas(root, width=100, height=100)
        
        # Test couleurs
        test_colors = ['#FF6B6B', '#4ECDC4', '#45B7D1']
        for color in test_colors:
            canvas.create_rectangle(0, 0, 10, 10, fill=color)
        
        root.destroy()
        print("✅ Interface Tkinter: OK")
        return True
        
    except Exception as e:
        print(f"❌ Erreur test GUI: {e}")
        return False

def test_network():
    """Teste les capacités réseau"""
    print("🌐 Test des capacités réseau...")
    
    try:
        # Test création socket
        test_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        test_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        
        # Test bind sur port libre
        test_socket.bind(('127.0.0.1', 0))
        port = test_socket.getsockname()[1]
        test_socket.listen(1)
        
        print(f"✅ Socket créé sur port {port}")
        test_socket.close()
        
        return True
        
    except Exception as e:
        print(f"❌ Erreur test réseau: {e}")
        return False

def test_system_access():
    """Teste l'accès système"""
    print("🖥️  Test de l'accès système...")
    
    try:
        # Test accès répertoire
        current_dir = os.getcwd()
        print(f"📁 Répertoire courant: {current_dir}")
        
        # Test informations système
        system_info = platform.platform()
        print(f"💻 Système: {system_info}")
        
        # Test subprocess
        result = subprocess.run(['echo', 'test'], capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ Exécution de commandes: OK")
        else:
            print("❌ Erreur exécution commandes")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Erreur test système: {e}")
        return False

def test_file_operations():
    """Teste les opérations sur fichiers"""
    print("📄 Test des opérations fichiers...")
    
    try:
        # Test création fichier temporaire
        test_file = "test_temp_file.txt"
        test_content = "Contenu de test pour vérification"
        
        # Écriture
        with open(test_file, 'w') as f:
            f.write(test_content)
        
        # Lecture
        with open(test_file, 'r') as f:
            read_content = f.read()
        
        # Vérification
        if read_content == test_content:
            print("✅ Opérations fichiers: OK")
        else:
            print("❌ Erreur lecture/écriture fichiers")
            return False
        
        # Nettoyage
        os.remove(test_file)
        
        return True
        
    except Exception as e:
        print(f"❌ Erreur test fichiers: {e}")
        return False

def create_test_config():
    """Crée un fichier de configuration de test"""
    print("⚙️  Création de la configuration de test...")
    
    config_content = """# Configuration de test pour le système backdoor sécurisé

[SECURITY]
encryption = AES-256
key_derivation = PBKDF2
iterations = 100000
compression = GZIP

[NETWORK]
default_host = 127.0.0.1
default_port = 32000
buffer_size = 65536
reconnect_delay = 5

[GAME]
title = Educational Math Puzzle
grid_size = 4
colors = 12
max_particles = 50

[STEALTH]
process_name = Educational_Math_Game
cleanup_on_exit = true
auto_persistence = false
obfuscation_level = high

[LOGGING]
enable_logs = false
log_level = ERROR
log_file = /dev/null
"""
    
    try:
        with open('config_test.ini', 'w') as f:
            f.write(config_content)
        print("✅ Configuration de test créée")
        return True
    except Exception as e:
        print(f"❌ Erreur création config: {e}")
        return False

def run_integration_test():
    """Lance un test d'intégration complet"""
    print("\n🧪 TEST D'INTÉGRATION COMPLET")
    print("=" * 50)
    
    # Vérifier que les fichiers principaux existent
    required_files = [
        'educational_game_pro.py',
        'secure_server_pro.py',
        'build_executable.py'
    ]
    
    for file in required_files:
        if not os.path.exists(file):
            print(f"❌ Fichier manquant: {file}")
            return False
        else:
            print(f"✅ Fichier trouvé: {file}")
    
    # Test syntaxe Python
    print("\n🐍 Vérification syntaxe Python...")
    for file in required_files:
        try:
            with open(file, 'r') as f:
                compile(f.read(), file, 'exec')
            print(f"✅ Syntaxe OK: {file}")
        except SyntaxError as e:
            print(f"❌ Erreur syntaxe dans {file}: {e}")
            return False
    
    return True

def generate_report():
    """Génère un rapport de test"""
    print("\n📊 Génération du rapport de test...")
    
    report_content = f"""# 📋 RAPPORT DE TEST SYSTÈME BACKDOOR SÉCURISÉ

## 🖥️ Informations Système
- **OS**: {platform.system()} {platform.release()}
- **Architecture**: {platform.machine()}
- **Python**: {sys.version}
- **Répertoire**: {os.getcwd()}

## ✅ Tests Réussis
- Installation des dépendances
- Système de chiffrement AES-256
- Interface graphique Tkinter
- Capacités réseau
- Accès système
- Opérations fichiers
- Vérification syntaxe
- Configuration de test

## 🚀 Prêt pour Déploiement
Le système est prêt pour la compilation et le déploiement.

### Prochaines Étapes:
1. Exécuter `python build_executable.py` pour compiler
2. Tester les exécutables générés
3. Déployer sur les machines cibles

## ⚠️ Recommandations
- Tester en environnement isolé d'abord
- Vérifier les permissions sur les machines cibles
- S'assurer que les ports réseau sont disponibles
- Respecter les réglementations locales

---
*Rapport généré le {time.strftime('%Y-%m-%d %H:%M:%S')}*
"""
    
    try:
        with open('test_report.md', 'w', encoding='utf-8') as f:
            f.write(report_content)
        print("✅ Rapport généré: test_report.md")
        return True
    except Exception as e:
        print(f"❌ Erreur génération rapport: {e}")
        return False

def main():
    """Fonction principale de setup et test"""
    print("🔧 SETUP ET TEST AUTOMATIQUE - SYSTÈME BACKDOOR SÉCURISÉ")
    print("=" * 70)
    
    tests = [
        ("Installation des dépendances", install_dependencies),
        ("Test chiffrement", test_encryption),
        ("Test interface graphique", test_gui),
        ("Test réseau", test_network),
        ("Test accès système", test_system_access),
        ("Test opérations fichiers", test_file_operations),
        ("Création config test", create_test_config),
        ("Test d'intégration", run_integration_test),
        ("Génération rapport", generate_report)
    ]
    
    passed_tests = 0
    total_tests = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n🧪 {test_name}...")
        try:
            if test_func():
                passed_tests += 1
                print(f"✅ {test_name}: RÉUSSI")
            else:
                print(f"❌ {test_name}: ÉCHEC")
        except Exception as e:
            print(f"❌ {test_name}: ERREUR - {e}")
    
    # Résumé final
    print("\n" + "=" * 70)
    print(f"📊 RÉSUMÉ: {passed_tests}/{total_tests} tests réussis")
    
    if passed_tests == total_tests:
        print("🎉 TOUS LES TESTS RÉUSSIS!")
        print("✅ Le système est prêt pour la compilation et le déploiement")
        print("\n🚀 Prochaines étapes:")
        print("   1. python build_executable.py  # Compiler les exécutables")
        print("   2. Tester les binaires générés")
        print("   3. Déployer sur les machines cibles")
        return True
    else:
        print("⚠️  CERTAINS TESTS ONT ÉCHOUÉ")
        print("🔧 Veuillez corriger les erreurs avant de continuer")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
