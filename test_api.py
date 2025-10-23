"""
Script de test rapide pour l'API ArtMix
Teste login et register avec les bons champs
"""

import requests
import json

BASE_URL = "http://127.0.0.1:8000/api"

def test_login():
    """Test de connexion"""
    print("\n🧪 TEST LOGIN")
    print("=" * 50)
    
    url = f"{BASE_URL}/auth/login/"
    data = {
        "email": "admin@artmix.com",
        "password": "admin123"
    }
    
    print(f"📤 POST {url}")
    print(f"📦 Data: {json.dumps(data, indent=2)}")
    
    try:
        response = requests.post(url, json=data)
        print(f"\n📥 Status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print("✅ LOGIN RÉUSSI!")
            print(f"👤 User: {result['user']['nom']} ({result['user']['email']})")
            print(f"🎭 Role: {result['user']['role']}")
            print(f"🔑 Access Token: {result['tokens']['access'][:50]}...")
            return result['tokens']['access']
        else:
            print(f"❌ ERREUR: {response.text}")
            return None
            
    except Exception as e:
        print(f"❌ EXCEPTION: {str(e)}")
        return None


def test_register():
    """Test d'inscription"""
    print("\n🧪 TEST REGISTER")
    print("=" * 50)
    
    url = f"{BASE_URL}/auth/register/"
    data = {
        "email": "test_user_" + str(int(requests.get("http://worldtimeapi.org/api/timezone/Etc/UTC").json()['unixtime'])) + "@example.com",
        "username": "test_user",
        "first_name": "Test",
        "last_name": "User",
        "password": "TestPass123!",
        "password_confirm": "TestPass123!",
        "role": "utilisateur"
    }
    
    print(f"📤 POST {url}")
    print(f"📦 Data: {json.dumps(data, indent=2)}")
    
    try:
        response = requests.post(url, json=data)
        print(f"\n📥 Status: {response.status_code}")
        
        if response.status_code == 201:
            result = response.json()
            print("✅ INSCRIPTION RÉUSSIE!")
            print(f"👤 User: {result['user']['nom']} ({result['user']['email']})")
            print(f"🎭 Role: {result['user']['role']}")
            print(f"💬 Message: {result['message']}")
            return True
        else:
            print(f"❌ ERREUR: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ EXCEPTION: {str(e)}")
        return False


def test_get_artworks(token):
    """Test récupération des œuvres"""
    print("\n🧪 TEST GET ARTWORKS")
    print("=" * 50)
    
    url = f"{BASE_URL}/artworks/"
    headers = {
        "Authorization": f"Bearer {token}"
    }
    
    print(f"📤 GET {url}")
    print(f"🔑 Authorization: Bearer {token[:30]}...")
    
    try:
        response = requests.get(url, headers=headers)
        print(f"\n📥 Status: {response.status_code}")
        
        if response.status_code == 200:
            artworks = response.json()
            print(f"✅ RÉCUPÉRATION RÉUSSIE!")
            print(f"🎨 Nombre d'œuvres: {len(artworks)}")
            
            if artworks:
                print("\n📋 Première œuvre:")
                first = artworks[0]
                print(f"  - Titre: {first.get('title', 'N/A')}")
                print(f"  - Style: {first.get('style', 'N/A')}")
                print(f"  - Créateur: {first.get('creator_name', 'N/A')}")
            
            return True
        else:
            print(f"❌ ERREUR: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ EXCEPTION: {str(e)}")
        return False


if __name__ == "__main__":
    print("\n" + "=" * 50)
    print("🚀 TESTS API ARTMIX")
    print("=" * 50)
    
    # Test 1: Login
    token = test_login()
    
    # Test 2: Register (avec email unique basé sur timestamp)
    # Commenté par défaut pour éviter de créer trop d'utilisateurs
    # test_register()
    
    # Test 3: Get artworks (si login réussi)
    if token:
        test_get_artworks(token)
    
    print("\n" + "=" * 50)
    print("✅ TESTS TERMINÉS")
    print("=" * 50 + "\n")
