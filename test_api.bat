@echo off
REM Simple API Testing Script for Windows

set BASE_URL=http://localhost:8000

echo 🧪 Testing School API
echo ====================
echo.

REM Test 1: Health Check
echo 1️⃣ Testing Health Check...
curl -s "%BASE_URL%/"
echo.
echo.

REM Test 2: Login
echo 2️⃣ Testing Login...
curl -s -X POST "%BASE_URL%/api/auth/login" -H "Content-Type: application/x-www-form-urlencoded" -d "username=admin&password=admin123"
echo.
echo.

REM Test 3: Get Berita (Public)
echo 3️⃣ Testing Get Berita (Public)...
curl -s "%BASE_URL%/api/berita"
echo.
echo.

REM Test 4: Get Gelombang Aktif (Public)
echo 4️⃣ Testing Get Gelombang Aktif (Public)...
curl -s "%BASE_URL%/api/ppdb/gelombang/aktif"
echo.
echo.

REM Test 5: Get Guru (Public)
echo 5️⃣ Testing Get Guru (Public)...
curl -s "%BASE_URL%/api/guru"
echo.
echo.

echo ✅ All tests completed!
echo.
echo 📚 Visit http://localhost:8000/docs for interactive API documentation
pause
