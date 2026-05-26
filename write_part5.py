path = "C:/Users/sujit/Desktop/fresh look/homepage.html"
part5 = (
    '<script>'
    '(function(){'
    'setInterval(function(){'
    'var links=Array.from(document.getElementsByTagName("a"))'
    '.concat(Array.from(document.getElementsByTagName("button")))'
    '.concat(Array.from(document.getElementsByTagName("p")))'
    '.concat(Array.from(document.getElementsByTagName("span")));'
    'var signupElem=links.find(function(el){'
    'return el.textContent.trim().toLowerCase().includes("create a new account")'
    '||el.textContent.trim().toLowerCase().includes("sign up")'
    '});'
    'if(signupElem&&!document.querySelector(".reseller-portal-link")){'
    'var container=signupElem.parentElement;'
    'var resellerLink=document.createElement("a");'
    'resellerLink.href="/reseller_login.html";'
    'resellerLink.innerText="Reseller Portal";'
    'resellerLink.style.color="#00f0ff";'
    'resellerLink.style.marginLeft="6px";'
    'resellerLink.style.textDecoration="none";'
    'resellerLink.style.fontSize="inherit";'
    'resellerLink.style.cursor="pointer";'
    'resellerLink.classList.add("reseller-portal-link");'
    'container.appendChild(resellerLink)'
    '}'
    '},1000)'
    '})()'
    '</script>\n'
    '</body>\n'
    '</html>\n'
)
with open(path, "a", encoding="utf-8") as f:
    f.write(part5)
print("Part5 appended", len(part5))

