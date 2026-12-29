
/* =====================================
ERGen - Global Angular Styles
===================================== */

/* Global Reset */
* {
margin: 0;
padding: 0;
box-sizing: border-box;
}

html, body {
min-height: 100%;
}

body {
font-family: Arial, Helvetica, sans-serif;
background-color: #f5f7fb;
color: #1f2937;
}

/* =====================================
Navbar
===================================== */

.navbar {
background-color: #ffffff;
border-bottom: 1px solid #e5e7eb;
padding: 0 30px;
box-shadow: 0 2px 5px rgba(0, 0, 0, 0.04);
}

.navbar-container {
max-width: 1400px;
margin: auto;
min-height: 65px;
display: flex;
align-items: center;
justify-content: space-between;
}

.navbar-brand {
font-size: 21px;
font-weight: bold;
color: #2563eb;
text-decoration: none;
}

.navbar-menu {
display: flex;
align-items: center;
gap: 25px;
list-style: none;
}

.nav-link {
text-decoration: none;
color: #4b5563;
font-size: 14px;
font-weight: 500;
padding: 10px 0;
transition: color 0.2s ease;
}

.nav-link:hover,
.nav-link.active {
color: #2563eb;
}

.nav-link.active {
border-bottom: 2px solid #2563eb;
}

/* =====================================
Main Content
===================================== */

.main-content {
max-width: 1400px;
margin: 30px auto;
padding: 0 30px;
}
