# -*- coding: utf-8 -*-
path = "C:/Users/sujit/Desktop/fresh look/homepage.html"

content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width,initial-scale=1.0,maximum-scale=1" />
<title>SUJITH CHEATS OFFICIAL - Premium Software Licensing</title>
<meta name="description" content="SUJITH CHEATS OFFICIAL - Premium authentication and licensing platform." />
<link rel="icon" type="image/png" href="/favicon.png" />
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" crossorigin href="app.css">
<style>
:root{--neon-cyan:#00f0ff;--neon-purple:#b400ff;--neon-pink:#ff00aa;--neon-green:#00ff88;--neon-red:#ff0044;--dark-bg:#0a0a0f;--dark-card:#12121a;--dark-border:#2a2a4a;--text-primary:#e0e0ff;--text-secondary:#8888aa;--font-main:"Inter",system-ui,sans-serif}
*{margin:0;padding:0;box-sizing:border-box}
body{background:var(--dark-bg);color:var(--text-primary);font-family:var(--font-main);min-height:100vh;position:relative}
body::before{content:"";position:fixed;top:0;left:0;right:0;bottom:0;background:radial-gradient(ellipse at 20% 50%,rgba(0,240,255,0.06) 0%,transparent 50%),radial-gradient(ellipse at 80% 20%,rgba(180,0,255,0.06) 0%,transparent 50%),radial-gradient(ellipse at 50% 80%,rgba(255,0,170,0.04) 0%,transparent 50%);pointer-events:none;z-index:0}
.navbar{position:fixed;top:0;left:0;right:0;z-index:1000;background:rgba(10,10,15,0.85);backdrop-filter:blur(20px);border-bottom:1px solid rgba(42,42,74,0.5);padding:0 2rem;height:64px;display:flex;align-items:center;justify-content:space-between}
.navbar-brand{display:flex;align-items:center;gap:.75rem;cursor:pointer}
.navbar-brand .icon{width:32px;height:32px;background:linear-gradient(135deg,var(--neon-cyan),var(--neon-purple));border-radius:6px;box-shadow:0 0 15px rgba(0,240,255,0.3)}
.navbar-brand div h1{font-size:1.1rem;font-weight:800;background:linear-gradient(135deg,var(--neon-cyan),var(--neon-purple),var(--neon-pink));-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;line-height:1.2}
.navbar-brand div p{font-size:.55rem;font-weight:700;color:var(--neon-cyan);text-transform:uppercase;letter-spacing:3px;text-shadow:0 0 8px rgba(0,240,255,0.5);line-height:1}
.nav-links{display:flex;align-items:center;gap:.5rem}
.nav-links a{color:var(--text-secondary);text-decoration:none;padding:.5rem 1rem;border-radius:.375rem;font-size:.875rem;font-weight:500;transition:all 0.3s}
.nav-links a:hover{color:var(--text-primary);background:rgba(0,240,255,0.05)}
.nav-links .btn-neon{background:linear-gradient(135deg,var(--neon-cyan),var(--neon-purple));color:#fff!important;font-weight:600;padding:.5rem 1.25rem}
.nav-links .btn-neon:hover{box-shadow:0 0 20px rgba(0,240,255,0.3);transform:translateY(-1px)}
.hero{position:relative;z-index:1;min-height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:2rem;padding-top:80px}
.hero-badge{display:inline-flex;align-items:center;gap:.5rem;background:rgba(0,240,255,0.08);border:1px solid rgba(0,240,255,0.15);padding:.4rem 1rem;border-radius:2rem;font-size:.75rem;color:var(--neon-cyan);margin-bottom:1.5rem;text-transform:uppercase;letter-spacing:1px;font-weight:600}
.hero h1{font-size:3.5rem;font-weight:900;line-height:1.1;margin-bottom:1rem;background:linear-gradient(135deg,var(--neon-cyan),var(--neon-purple),var(--neon-pink));-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
.hero p{font-size:1.1rem;color:var(--text-secondary);max-width:600px;margin-bottom:2rem;line-height:1.7}
.hero-actions{display:flex;gap:1rem;flex-wrap:wrap;justify-content:center}
.hero-actions a{padding:.75rem 2rem;border-radius:.5rem;font-weight:600;font-size:.95rem;text-decoration:none;transition:all 0.3s}
.hero-actions .primary{background:linear-gradient(135deg,var(--neon-cyan),var(--neon-purple));color:#fff}
.hero-actions .primary:hover{box-shadow:0 0 25px rgba(0,240,255,0.3),0 0 50px rgba(180,0,255,0.15);transform:translateY(-2px)}
.hero-actions .secondary{background:transparent;color:var(--text-primary);border:1px solid var(--dark-border)}
.hero-actions .secondary:hover{border-color:var(--neon-cyan);box-shadow:0 0 15px rgba(0,240,255,0.1)}
.features{position:relative;z-index:1;padding:4rem 2rem;max-width:1200px;margin:0 auto}
.features-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:1.5rem;margin-top:2rem}
.feature-card{background:var(--dark-card);border:1px solid var(--dark-border);padding:1.5rem;border-radius:.75rem;transition:all 0.3s}
.feature-card:hover{border-color:var(--neon-cyan);box-shadow:0 0 20px rgba(0,240,255,0.05);transform:translateY(-2px)}
.feature-card .icon{width:40px;height:40px;border-radius:.5rem;display:flex;align-items:center;justify-content:center;margin-bottom:1rem;font-size:1.25rem}
.feature-card h3{font-size:1rem;font-weight:700;margin-bottom:.5rem}
.feature-card p{font-size:.85rem;color:var(--text-secondary);line-height:1.6}
.footer{position:relative;z-index:1;text-align:center;padding:2rem;border-top:1px solid var(--dark-border);color:var(--text-secondary);font-size:.8rem}
@media(max-width:768px){.hero h1{font-size:2rem}.hero p{font-size:.95rem}.navbar{padding:0 1rem}.nav-links a{padding:.4rem .75rem;font-size:.8rem}.nav-links .btn-neon{padding:.4rem 1rem}}
</style>
</head>
<body>
<nav class="navbar">
<div class="navbar-brand" onclick="window.location.href='/'"><div class="icon"></div><div><h1>SUJITH CHEATS</h1><p>OFFICIAL</p></div></div>
<div class="nav-links">
<a href="/key-auth.html">Key Auth</a>
<a href="/login.html">Login</a>
<a href="/register.html">Register</a>
<a href="/admin.html" class="btn-neon">Admin</a>
</div>
</nav>
<section class="hero">
<div class="hero-badge">Premium Licensing Platform</div>
<h1>SUJITH CHEATS<br />OFFICIAL</h1>
<p>Secure authentication and license management system. Generate, validate, and manage software licenses with enterprise-grade protection.</p>
<div class="hero-actions">
<a href="/key-auth.html" class="primary">Authenticate Key</a>
<a href="/login.html" class="secondary">Login</a>
<a href="/register.html" class="secondary">Register</a>
</div>
</section>
<section class="features">
<div class="features-grid">
<div class="feature-card"><div class="icon" style="background:rgba(0,240,255,0.1);color:var(--neon-cyan)">&#128274;</div><h3>License Management</h3><p>Generate, validate, and revoke licenses with real-time verification and HWID binding.</p></div>
<div class="feature-card"><div class="icon" style="background:rgba(180,0,255,0.1);color:var(--neon-purple)">&#128101;</div><h3>Reseller System</h3><p>Full reseller management with credit-based distribution. Track sales and control access.</p></div>
<div class="feature-card"><div class="icon" style="background:rgba(255,0,170,0.1);color:var(--neon-pink)">&#9881;</div><h3>Bot Integration</h3><p>Telegram and Discord bot support for automated license generation, HWID resets, and more.</p></div>
<div class="feature-card"><div class="icon" style="background:rgba(0,255,136,0.1);color:var(--neon-green)">&#128200;</div><h3>Analytics Dashboard</h3><p>Comprehensive analytics with real-time stats on licenses, users, and application usage.</p></div>
</div>
</section>
<footer class="footer">&copy; 2026 SUJITH CHEATS OFFICIAL. All rights reserved. | Powered by KeyAuth</footer>
<script>(function(){setInterval(function(){var links=Array.from(document.getElementsByTagName("a")).concat(Array.from(document.getElementsByTagName("button"))).concat(Array.from(document.getElementsByTagName("p"))).concat(Array.from(document.getElementsByTagName("span")));var signupElem=links.find(function(el){return el.textContent.trim().toLowe
