// Civicall Application Test Script
// Run this in the browser console to test all features

console.log('🚀 Civicall Application Test Suite');
console.log('=====================================');

// Test 1: Check if React is loaded
console.log('\n✅ Test 1: React Environment');
if (typeof React !== 'undefined') {
    console.log('✓ React is loaded');
} else {
    console.log('✗ React not found');
}

// Test 2: Check if React Router is working
console.log('\n✅ Test 2: React Router');
if (typeof window !== 'undefined' && window.location) {
    console.log('✓ Current route:', window.location.pathname);
} else {
    console.log('✗ Router not accessible');
}

// Test 3: Check if API endpoints are accessible
console.log('\n✅ Test 3: API Connectivity');
async function testAPI() {
    try {
        const response = await fetch('http://localhost:8000/api/communities/');
        if (response.ok) {
            console.log('✓ Backend API is accessible');
        } else {
            console.log('✗ Backend API returned:', response.status);
        }
    } catch (error) {
        console.log('✗ Backend API error:', error.message);
    }
}

// Test 4: Check authentication context
console.log('\n✅ Test 4: Authentication Context');
if (typeof window !== 'undefined' && window.localStorage) {
    const token = localStorage.getItem('token');
    if (token) {
        console.log('✓ Authentication token found');
    } else {
        console.log('ℹ No authentication token (user not logged in)');
    }
} else {
    console.log('✗ Local storage not accessible');
}

// Test 5: Check if all required libraries are loaded
console.log('\n✅ Test 5: Required Libraries');
const requiredLibs = [
    'React',
    'ReactDOM',
    'axios',
    'react-router-dom'
];

requiredLibs.forEach(lib => {
    if (typeof window[lib] !== 'undefined' || typeof window !== 'undefined' && window[lib]) {
        console.log(`✓ ${lib} is loaded`);
    } else {
        console.log(`✗ ${lib} not found`);
    }
});

// Test 6: Check CSS framework
console.log('\n✅ Test 6: CSS Framework');
const tailwindCheck = document.querySelector('[class*="bg-"]') || 
                     document.querySelector('[class*="text-"]') ||
                     document.querySelector('[class*="p-"]');
if (tailwindCheck) {
    console.log('✓ Tailwind CSS classes detected');
} else {
    console.log('ℹ Tailwind CSS classes not detected (may be normal)');
}

// Test 7: Check for common UI elements
console.log('\n✅ Test 7: UI Components');
const uiElements = {
    'Navigation': document.querySelector('nav') || document.querySelector('[role="navigation"]'),
    'Main Content': document.querySelector('main') || document.querySelector('.main-content'),
    'Sidebar': document.querySelector('aside') || document.querySelector('.sidebar'),
    'Buttons': document.querySelectorAll('button').length,
    'Forms': document.querySelectorAll('form').length
};

Object.entries(uiElements).forEach(([name, element]) => {
    if (element && element.length !== undefined) {
        console.log(`✓ ${name}: ${element.length} found`);
    } else if (element) {
        console.log(`✓ ${name} found`);
    } else {
        console.log(`ℹ ${name} not found`);
    }
});

// Test 8: Performance check
console.log('\n✅ Test 8: Performance');
const loadTime = performance.now();
console.log(`✓ Page load time: ${loadTime.toFixed(2)}ms`);

// Test 9: Browser compatibility
console.log('\n✅ Test 9: Browser Compatibility');
const browserFeatures = {
    'ES6 Support': typeof Promise !== 'undefined',
    'Fetch API': typeof fetch !== 'undefined',
    'Local Storage': typeof localStorage !== 'undefined',
    'Session Storage': typeof sessionStorage !== 'undefined',
    'Web Workers': typeof Worker !== 'undefined'
};

Object.entries(browserFeatures).forEach(([feature, supported]) => {
    console.log(`${supported ? '✓' : '✗'} ${feature}`);
});

// Test 10: Application state
console.log('\n✅ Test 10: Application State');
const appState = {
    'Current URL': window.location.href,
    'User Agent': navigator.userAgent,
    'Screen Size': `${window.innerWidth}x${window.innerHeight}`,
    'Viewport': `${window.visualViewport?.width || 'N/A'}x${window.visualViewport?.height || 'N/A'}`,
    'Online Status': navigator.onLine ? 'Online' : 'Offline'
};

Object.entries(appState).forEach(([key, value]) => {
    console.log(`ℹ ${key}: ${value}`);
});

// Run API test
testAPI();

console.log('\n🎉 Test suite completed!');
console.log('Check the results above for any issues.');
console.log('\nFor manual testing:');
console.log('1. Try logging in/registering');
console.log('2. Navigate between pages');
console.log('3. Test form submissions');
console.log('4. Check responsive design');
console.log('5. Verify error handling');

// Export test function for manual use
window.runCivicallTests = function() {
    console.clear();
    console.log('🚀 Running Civicall Tests...');
    // Re-run all tests
    location.reload();
}; 