#!/bin/bash
# Simple API Testing Script

BASE_URL="http://localhost:8000"

echo "🧪 Testing School API"
echo "===================="
echo ""

# Test 1: Health Check
echo "1️⃣ Testing Health Check..."
curl -s "$BASE_URL/" | python -m json.tool
echo ""
echo ""

# Test 2: Login
echo "2️⃣ Testing Login..."
TOKEN_RESPONSE=$(curl -s -X POST "$BASE_URL/api/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=admin123")

echo "$TOKEN_RESPONSE" | python -m json.tool
TOKEN=$(echo "$TOKEN_RESPONSE" | python -c "import sys, json; print(json.load(sys.stdin)['access_token'])")
echo ""
echo "✅ Token obtained: ${TOKEN:0:50}..."
echo ""
echo ""

# Test 3: Get Berita (Public)
echo "3️⃣ Testing Get Berita (Public)..."
curl -s "$BASE_URL/api/berita" | python -m json.tool
echo ""
echo ""

# Test 4: Get Gelombang Aktif (Public)
echo "4️⃣ Testing Get Gelombang Aktif (Public)..."
curl -s "$BASE_URL/api/ppdb/gelombang/aktif" | python -m json.tool
echo ""
echo ""

# Test 5: Get Guru (Public)
echo "5️⃣ Testing Get Guru (Public)..."
curl -s "$BASE_URL/api/guru" | python -m json.tool
echo ""
echo ""

# Test 6: Create Berita (Protected - Admin)
echo "6️⃣ Testing Create Berita (Protected)..."
curl -s -X POST "$BASE_URL/api/berita" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Test Berita dari API",
    "slug": "test-berita-dari-api",
    "content": "Ini adalah test berita yang dibuat melalui API",
    "category_id": "4ad65528-3551-4ae4-bfbe-fe2a81a40d1e",
    "status": "published"
  }' | python -m json.tool
echo ""
echo ""

echo "✅ All tests completed!"
echo ""
echo "📚 Visit http://localhost:8000/docs for interactive API documentation"
