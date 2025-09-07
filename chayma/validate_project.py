#!/usr/bin/env python3
"""
Script de validation finale pour le projet Flask Dashboard
"""

import sys
import importlib
from pathlib import Path

def test_data_processing():
    """Test complet du pipeline de traitement des données"""
    print("🔍 Test du pipeline de traitement des données...")
    
    try:
        # Import des modules
        clustering = importlib.import_module('clustering')
        business_analysis = importlib.import_module('business_analysis')
        
        # Test du chargement des données
        results = clustering.load_results_for_streamlit()
        if not results:
            print("❌ Impossible de charger les résultats de clustering")
            return False
        
        print(f"✅ Données chargées: {results['clustered_data'].shape[0]} pays")
        print(f"✅ Nombre de clusters: {len(results['cluster_centers'])}")
        print(f"✅ Features disponibles: {len(results['feature_names'])}")
        
        # Test de l'analyse des clusters
        df = results['clustered_data']
        
        # Test des fonctions d'analyse business disponibles
        if hasattr(business_analysis, 'analyze_clusters'):
            print("✅ Module d'analyse business disponible")
        
        return True
        
    except Exception as e:
        print(f"❌ Erreur dans le traitement des données: {e}")
        return False

def test_flask_app():
    """Test de l'application Flask"""
    print("🔍 Test de l'application Flask...")
    
    try:
        # Import de l'app Flask
        app_module = importlib.import_module('app')
        app = app_module.app
        
        # Test du chargement des données
        data_loaded = app_module.load_data()
        if not data_loaded:
            print("❌ Données non chargées dans Flask")
            return False
        
        print("✅ Application Flask initialisée")
        print("✅ Données chargées dans Flask")
        
        # Test des endpoints avec un client de test
        with app.test_client() as client:
            endpoints_to_test = [
                ('/', 'Page principale'),
                ('/api/cluster-distribution', 'Distribution des clusters'),
                ('/api/available-features', 'Features disponibles'),
            ]
            
            for endpoint, description in endpoints_to_test:
                response = client.get(endpoint)
                if response.status_code == 200:
                    print(f"✅ {description}: OK")
                else:
                    print(f"❌ {description}: {response.status_code}")
                    return False
        
        return True
        
    except Exception as e:
        print(f"❌ Erreur dans l'application Flask: {e}")
        return False

def test_file_structure():
    """Test de la structure des fichiers finaux"""
    print("🔍 Test de la structure des fichiers...")
    
    required_files = {
        'app.py': 'Application Flask principale',
        'clustering.py': 'Module de clustering',
        'business_analysis.py': 'Module d\'analyse business',
        'requirements.txt': 'Dépendances Python',
        'run_dashboard.py': 'Script de lancement',
        'README.md': 'Documentation',
        'templates/index.html': 'Template principal',
        'static/css/style.css': 'Styles CSS',
        'static/js/dashboard.js': 'JavaScript',
    }
    
    missing_files = []
    for file_path, description in required_files.items():
        if not Path(file_path).exists():
            missing_files.append(f"{file_path} ({description})")
        else:
            print(f"✅ {description}")
    
    if missing_files:
        print(f"❌ Fichiers manquants: {missing_files}")
        return False
    
    # Vérifier qu'il n'y a pas de fichiers en double
    obsolete_patterns = ['main.py', '*_old.*', '*_backup.*', '*_fixed.*', '*_copy.*']
    obsolete_found = []
    
    for pattern in obsolete_patterns:
        for file in Path('.').glob(pattern):
            if file.is_file():
                obsolete_found.append(str(file))
    
    if obsolete_found:
        print(f"⚠️  Fichiers obsolètes trouvés: {obsolete_found}")
        print("   Considérez les supprimer pour éviter la confusion")
    else:
        print("✅ Aucun fichier obsolète détecté")
    
    return True

def main():
    """Test principal"""
    print("=" * 60)
    print("🧪 VALIDATION FINALE DU PROJET")
    print("=" * 60)
    
    tests = [
        ("Structure des fichiers", test_file_structure),
        ("Pipeline de données", test_data_processing),
        ("Application Flask", test_flask_app),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"\n{test_name.upper()}")
        print("-" * len(test_name))
        result = test_func()
        results.append(result)
    
    print("\n" + "=" * 60)
    print("📊 RÉSULTATS FINAUX")
    print("=" * 60)
    
    passed = sum(results)
    total = len(results)
    
    print(f"Tests réussis: {passed}/{total}")
    
    if passed == total:
        print("\n🎉 VALIDATION RÉUSSIE!")
        print("✅ Le projet Flask Dashboard est prêt à être utilisé")
        print("\n📋 COMMANDES POUR DÉMARRER:")
        print("   python run_dashboard.py")
        print("   ou")
        print("   python app.py")
        print("\n🌐 URL: http://localhost:5000")
        
    else:
        print("\n❌ VALIDATION ÉCHOUÉE")
        print("Certains tests ont échoué. Veuillez corriger les problèmes.")
        sys.exit(1)

if __name__ == "__main__":
    main()
