#!/usr/bin/env python3
"""
🚀 GUIDE COMPLET D'EXÉCUTION DU DASHBOARD
========================================

Ce script vous guide dans l'ordre d'exécution correct pour démarrer
le Global Trade Clustering Dashboard.
"""

import os
import sys
import subprocess
import importlib

def check_file_exists(filename):
    """Vérifier si un fichier existe"""
    return os.path.exists(filename)

def run_script(script_name, description):
    """Exécuter un script et afficher le résultat"""
    print(f"\n📋 {description}")
    print("=" * 50)
    
    if not check_file_exists(script_name):
        print(f"❌ ERREUR: {script_name} n'existe pas!")
        return False
    
    try:
        result = subprocess.run([sys.executable, script_name], 
                              capture_output=True, text=True, timeout=300)
        
        if result.returncode == 0:
            print(f"✅ {script_name} exécuté avec succès!")
            if result.stdout:
                print("📤 Sortie:")
                print(result.stdout[:500] + "..." if len(result.stdout) > 500 else result.stdout)
            return True
        else:
            print(f"❌ Erreur dans {script_name}:")
            print(result.stderr)
            return False
            
    except subprocess.TimeoutExpired:
        print(f"⏰ Timeout: {script_name} prend trop de temps")
        return False
    except Exception as e:
        print(f"❌ Erreur inattendue: {e}")
        return False

def check_data_files():
    """Vérifier la présence des fichiers de données"""
    print("\n🔍 VÉRIFICATION DES FICHIERS DE DONNÉES")
    print("=" * 50)
    
    required_files = [
        "commodity_trade_statistics_data.csv",
        "streamlit_data/clustering_results.csv",
        "streamlit_data/kmeans_model.pkl",
        "streamlit_data/scaler.pkl",
        "streamlit_data/feature_names.json",
        "streamlit_data/cluster_centers.csv"
    ]
    
    missing_files = []
    for file in required_files:
        if check_file_exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} MANQUANT")
            missing_files.append(file)
    
    return len(missing_files) == 0

def main():
    """Fonction principale"""
    print("🌍 GLOBAL TRADE CLUSTERING DASHBOARD")
    print("=" * 50)
    print("Guide d'exécution étape par étape")
    print()
    
    # Étape 1: Vérifier l'environnement
    print("📦 ÉTAPE 1: Vérification de l'environnement")
    print("-" * 40)
    
    required_modules = ['pandas', 'numpy', 'sklearn', 'flask', 'plotly']
    missing_modules = []
    
    for module in required_modules:
        try:
            importlib.import_module(module)
            print(f"✅ {module}")
        except ImportError:
            print(f"❌ {module} MANQUANT")
            missing_modules.append(module)
    
    if missing_modules:
        print(f"\n⚠️  Modules manquants: {', '.join(missing_modules)}")
        print("Installez-les avec: pip install " + " ".join(missing_modules))
        return
    
    # Étape 2: Vérifier les scripts
    print("\n📋 ÉTAPE 2: Vérification des scripts")
    print("-" * 40)
    
    scripts_info = [
        ("create_sample_data.py", "🎲 Génération de données de test", True),
        ("clustering.py", "🔬 Algorithmes de clustering", False),  # Peut être long
        ("business_analysis.py", "📊 Module d'analyse business", False),  # Import seulement
        ("regression_predicting.py", "📈 Module de prédiction", False),  # Import seulement
        ("app.py", "🌐 Application Flask", False)  # Ne pas exécuter maintenant
    ]
    
    for script, desc, should_run in scripts_info:
        exists = check_file_exists(script)
        status = "✅" if exists else "❌"
        action = " (À EXÉCUTER)" if should_run and exists else " (Module disponible)" if exists else " (MANQUANT)"
        print(f"{status} {script} - {desc}{action}")
    
    # Étape 3: Ordre d'exécution recommandé
    print("\n🚀 ÉTAPE 3: ORDRE D'EXÉCUTION RECOMMANDÉ")
    print("-" * 40)
    
    execution_order = [
        {
            "step": 1,
            "script": "create_sample_data.py",
            "description": "Créer des données de test (25 pays, 3 clusters)",
            "expected_output": "Sample data created successfully!",
            "required": True
        },
        {
            "step": 2,
            "script": "clustering.py",
            "description": "Générer le clustering (OPTIONNEL si données réelles)",
            "expected_output": "All results saved to 'streamlit_data' directory",
            "required": False
        },
        {
            "step": 3,
            "script": "app.py",
            "description": "Démarrer l'application Flask",
            "expected_output": "Running on http://127.0.0.1:5000",
            "required": True
        }
    ]
    
    for item in execution_order:
        status = "🔥 OBLIGATOIRE" if item["required"] else "⚡ OPTIONNEL"
        print(f"\n{item['step']}. {status}")
        print(f"   📄 Script: {item['script']}")
        print(f"   📋 But: {item['description']}")
        print(f"   ✅ Sortie attendue: {item['expected_output']}")
    
    # Étape 4: Informations sur les modules
    print("\n📚 ÉTAPE 4: RÔLE DES MODULES")
    print("-" * 40)
    
    modules_info = [
        {
            "name": "business_analysis.py",
            "purpose": "Analyse des clusters commerciaux",
            "functions": ["analyze_clusters()", "create_cluster_profiles()"],
            "usage": "Importé par app.py pour l'endpoint /api/business-analysis"
        },
        {
            "name": "regression_predicting.py", 
            "purpose": "Modèles de prédiction commerciale",
            "functions": ["create_trade_prediction_model()", "predict_future_trade()"],
            "usage": "Module autonome pour prédictions avancées (non utilisé actuellement)"
        }
    ]
    
    for module in modules_info:
        print(f"\n📦 {module['name']}")
        print(f"   🎯 But: {module['purpose']}")
        print(f"   ⚙️  Fonctions: {', '.join(module['functions'])}")
        print(f"   🔗 Utilisation: {module['usage']}")
    
    # Étape 5: Commandes rapides
    print("\n⚡ ÉTAPE 5: COMMANDES RAPIDES POUR DÉMARRER")
    print("-" * 40)
    print()
    print("🔸 Démarrage rapide avec données de test:")
    print("   python create_sample_data.py")
    print("   python app.py")
    print()
    print("🔸 Démarrage avec données réelles (plus long):")
    print("   python clustering.py  # Peut prendre 5-10 minutes")
    print("   python app.py")
    print()
    print("🔸 Vérification de l'état:")
    print("   python -c \"from app import clustering_results; print('✅ Données OK' if clustering_results else '❌ Pas de données')\"")
    
    print("\n🎉 Guide terminé!")
    print("Pour plus d'aide, consultez les scripts individuels.")

if __name__ == "__main__":
    main()
