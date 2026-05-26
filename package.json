<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1" />
    <title>KeyAuth Manager - Software Licensing Platform</title>
    <meta name="description" content="The complete authentication and licensing platform. Manage applications, licenses, users, and tokens from a single powerful dashboard." />
    <link rel="icon" type="image/png" href="/favicon.png" />
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Architects+Daughter&family=DM+Sans:ital,opsz,wght@0,9..40,100..1000;1,9..40,100..1000&family=Fira+Code:wght@300..700&family=Geist+Mono:wght@100..900&family=Geist:wght@100..900&family=IBM+Plex+Mono:ital,wght@0,100;0,200;0,300;0,400;0,500;0,600;0,700;1,100;1,200;1,300;1,400;1,500;1,600;1,700&family=IBM+Plex+Sans:ital,wght@0,100..700;1,100..700&family=Inter:ital,opsz,wght@0,14..32,100..900;1,14..32,100..900&family=JetBrains+Mono:ital,wght@0,100..800;1,100..800&family=Libre+Baskerville:ital,wght@0,400;0,700;1,400&family=Lora:ital,wght@0,400..700;1,400..700&family=Merriweather:ital,opsz,wght@0,18..144,300..900;1,18..144,300..900&family=Montserrat:ital,wght@0,100..900;1,100..900&family=Open+Sans:ital,wght@0,300..800;1,300..800&family=Outfit:wght@100..900&family=Oxanium:wght@200..800&family=Playfair+Display:ital,wght@0,400..900;1,400..900&family=Plus+Jakarta+Sans:ital,wght@0,200..800;1,200..800&family=Poppins:ital,wght@0,100;0,200;0,300;0,400;0,500;0,600;0,700;0,800;0,900;1,100;1,200;1,300;1,400;1,500;1,600;1,700;1,800;1,900&family=Roboto+Mono:ital,wght@0,100..700;1,100..700&family=Roboto:ital,wght@0,100..900;1,100..900&family=Source+Code+Pro:ital,wght@0,200..900;1,200..900&family=Source+Serif+4:ital,opsz,wght@0,8..60,200..900;1,8..60,200..900&family=Space+Grotesk:wght@300..700&family=Space+Mono:ital,wght@0,400;0,700;1,400;1,700&display=swap" rel="stylesheet">
    <script type="module" crossorigin src="/assets/index-B868_4C-.js"></script>
    <link rel="stylesheet" crossorigin href="/assets/index-Czo9N4h6.css">
  </head>
  <body>
    <div id="root"></div>
    <script>
      (function() {
        // Inject Login Link
        setInterval(() => {
          const links = Array.from(document.getElementsByTagName('a'))
            .concat(Array.from(document.getElementsByTagName('button')))
            .concat(Array.from(document.getElementsByTagName('p')))
            .concat(Array.from(document.getElementsByTagName('span')));
          
          const signupElem = links.find(el => 
            el.textContent.trim().toLowerCase().includes('create a new account') || 
            el.textContent.trim().toLowerCase().includes('sign up')
          );

          if (signupElem && !document.querySelector('.reseller-portal-link')) {
            const container = signupElem.parentElement;
            const resellerLink = document.createElement('a');
            resellerLink.href = '/reseller_login.html';
            resellerLink.innerText = ' • Reseller Portal';
            resellerLink.style.color = '#9d5ae5';
            resellerLink.style.marginLeft = '6px';
            resellerLink.style.textDecoration = 'none';
            resellerLink.style.fontSize = 'inherit';
            resellerLink.style.cursor = 'pointer';
            resellerLink.classList.add('reseller-portal-link');
            container.appendChild(resellerLink);
          }
        }, 1000);

        // Inject Admin Sidebar Reseller Link
        setInterval(() => {
          const settingsLink = document.querySelector('a[href="/dashboard/settings"]');
          if (settingsLink && !document.querySelector('.admin-reseller-sidebar-link')) {
              const clone = settingsLink.cloneNode(true);
              clone.classList.add('admin-reseller-sidebar-link');
              clone.classList.remove('text-primary'); // Remove active state if copied while on settings page
              clone.href = '/admin_resellers.html';
              clone.innerHTML = '<svg width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24" style="margin-right:0.75rem;"><path d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z"></path></svg> Resellers';
              // Find the parent element (likely a column layout) and append/insert after
              settingsLink.insertAdjacentElement('afterend', clone);
          }

          if (settingsLink && !document.querySelector('.admin-bot-sidebar-link')) {
              const cloneBot = settingsLink.cloneNode(true);
              cloneBot.classList.add('admin-bot-sidebar-link');
              cloneBot.classList.remove('text-primary'); 
              cloneBot.href = '/admin_bots.html';
              cloneBot.innerHTML = '<svg width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24" style="margin-right:0.75rem;"><path d="M12 2a2 2 0 012 2v2a2 2 0 01-2 2 2 2 0 01-2-2V4a2 2 0 012-2zm4.5 10a1.5 1.5 0 100-3 1.5 1.5 0 000 3zm-9 0a1.5 1.5 0 100-3 1.5 1.5 0 000 3zM21 16H3v2h18v-2zm-1.5-6h-15v4h15v-4z"></path></svg> Bots';
              settingsLink.insertAdjacentElement('afterend', cloneBot);
          }
        }, 1000);
      })();
    </script>
  </body>
</html>