path = "C:/Users/sujit/Desktop/fresh look/homepage.html"
part3 = (
    '<nav class="navbar">\n'
    '<div class="navbar-brand" onclick="window.location.href=\'/\'">'
    '<div class="icon"></div>'
    '<div><h1>SUJITH CHEATS</h1><p>OFFICIAL</p></div>'
    '</div>\n'
    '<div class="nav-links">\n'
    '<a href="/key-auth.html">Key Auth</a>\n'
    '<a href="/login.html">Login</a>\n'
    '<a href="/register.html">Register</a>\n'
    '<a href="/admin.html" class="btn-neon">Admin</a>\n'
    '</div>\n'
    '</nav>\n'
    '<section class="hero">\n'
    '<div class="hero-badge">Premium Licensing Platform</div>\n'
    '<h1>SUJITH CHEATS<br />OFFICIAL</h1>\n'
    '<p>Secure authentication and license management system. Generate, validate, and manage software licenses with enterprise-grade protection.</p>\n'
    '<div class="hero-actions">\n'
    '<a href="/key-auth.html" class="primary">Authenticate Key</a>\n'
    '<a href="/login.html" class="secondary">Login</a>\n'
    '<a href="/register.html" class="secondary">Register</a>\n'
    '</div>\n'
    '</section>\n'
)
with open(path, "a", encoding="utf-8") as f:
    f.write(part3)
print("Part3 appended", len(part3))

