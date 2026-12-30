/* ==========================================================
   AUDIOGEN — code commun à toutes les pages.
   Tout est facultatif : chaque page n'a qu'une partie de ces
   éléments, et le code ne tombe pas quand il en manque un.

   Les réglages sont dans CONFIG, juste en dessous.
   ========================================================== */

var CONFIG = {
  /* Les plugins sont gratuits. On demande une adresse avant de livrer, et
     chaque téléchargement est consigné côté serveur pour pouvoir les compter.
       go        : enregistre l'adresse et rend un jeton valable 15 minutes
       livraison : sert le fichier contre ce jeton
     Les .zip ne sont nulle part en libre accès : ils vivent dans le stockage
     privé du serveur, jamais dans le dépôt du site. */
  go:        "https://fichiers.audiogen-plugin.workers.dev/go",
  livraison: "https://fichiers.audiogen-plugin.workers.dev/dl",
  mail:      "audiogen.plugin@gmail.com"
};


(function(){
  "use strict";
  /* ---- les conditions vivent à côté du site, dans la même page ---- */
  var principal = document.querySelector("main"),
      cgv = document.getElementById("conditions");

  function router(){
    if(!cgv) return;
    var vue = location.hash.replace("#","") === "conditions";
    cgv.hidden = !vue;
    if(principal) principal.hidden = vue;
    if(vue) window.scrollTo(0, 0);
  }
  router();
  window.addEventListener("hashchange", router);

  /* ---- le formulaire de téléchargement ----
     Une adresse, un bouton. On envoie l'adresse au serveur, il rend un jeton,
     et c'est ce jeton qui ouvre le fichier. L'adresse ne passe jamais dans
     l'adresse de la page. ---- */
  Array.prototype.forEach.call(document.querySelectorAll("[data-buy]"), function(box){
    var nom = box.getAttribute("data-buy");

    var form = document.createElement("form");
    form.className = "prendre";
    form.noValidate = false;

    var champ = document.createElement("input");
    champ.type = "email"; champ.required = true;
    champ.name = "mail"; champ.autocomplete = "email";
    champ.placeholder = "ton adresse mail";
    champ.setAttribute("aria-label", "Ton adresse mail, pour recevoir " + nom);

    var btn = document.createElement("button");
    btn.type = "submit"; btn.className = "btn";
    btn.textContent = "Recevoir par mail";

    var note = document.createElement("p");
    note.className = "note";
    note.textContent = "Gratuit. Le lien arrive par mail ; l'adresse sert aussi à "
                     + "prévenir des mises à jour, rien d'autre.";

    /* La ligne qui s'affiche quand on connaît déjà l'adresse : un seul clic
       pour les plugins suivants, et de quoi en changer. */
    var connu = document.createElement("p");
    connu.className = "note connu"; connu.hidden = true;

    var dit = document.createElement("p");
    dit.className = "dit"; dit.hidden = true;
    dit.setAttribute("role", "status");

    form.appendChild(champ); form.appendChild(btn);
    box.appendChild(form); box.appendChild(connu); box.appendChild(note); box.appendChild(dit);

    /* L'adresse est retenue par le navigateur : une fois donnée sur un
       plugin, les deux autres se demandent en un clic. Le stockage peut
       échouer (navigation privée) : ce n'est jamais bloquant. */
    function retenu(){ try { return localStorage.getItem("audiogen:mail") || ""; } catch(e){ return ""; } }
    function retiens(m){ try { localStorage.setItem("audiogen:mail", m); } catch(e){} }
    function oublie(){ try { localStorage.removeItem("audiogen:mail"); } catch(e){} }

    function montreConnu(){
      var m = retenu();
      if(!m){ champ.hidden = false; champ.required = true; connu.hidden = true; return; }
      champ.value = m;
      champ.hidden = true; champ.required = false;
      connu.hidden = false;
      connu.textContent = "Au nom de " + m + ". ";
      var chg = document.createElement("button");
      chg.type = "button"; chg.className = "lien-sobre";
      chg.textContent = "Ce n'est pas toi ?";
      chg.addEventListener("click", function(){
        oublie(); champ.value = ""; montreConnu(); champ.focus();
      });
      connu.appendChild(chg);
    }
    montreConnu();

    function parle(texte, raté){
      dit.hidden = false;
      dit.textContent = texte;
      dit.classList.toggle("raté", !!raté);
    }

    form.addEventListener("submit", function(e){
      e.preventDefault();
      if(!champ.hidden && !champ.checkValidity()){ champ.reportValidity(); return; }
      if(!champ.value){ champ.hidden = false; champ.required = true; champ.focus(); return; }

      btn.disabled = true;
      var avant = btn.textContent;
      btn.textContent = "Un instant";

      var corps = new URLSearchParams();
      corps.set("mail", champ.value);
      corps.set("p", nom);

      fetch(CONFIG.go, {
        method: "POST",
        headers: { "Content-Type": "application/x-www-form-urlencoded" },
        body: corps.toString()
      }).then(function(r){
        return r.json().then(function(j){ return { ok: r.ok, status: r.status, j: j }; });
      }).then(function(res){
        /* Le serveur peut encore livrer en direct tant que l'envoi par mail
           n'est pas branche : on suit ce qu'il repond. */
        if(res.ok && res.j.jeton){
          retiens(champ.value.trim().toLowerCase());
          window.location.href = CONFIG.livraison + "?p=" + encodeURIComponent(nom) +
                                 "&t=" + encodeURIComponent(res.j.jeton);
          parle("C'est parti. L'archive contient le dossier .vst3 : copie-le dans "
              + "C:\\Program Files\\Common Files\\VST3, puis relance la recherche "
              + "de plugins dans ton logiciel.");
          form.hidden = true; note.hidden = true; connu.hidden = true;
          return;
        }
        if(!res.ok || !res.j.envoye){
          var e = res.j && res.j.erreur;
          parle(e === "adresse"      ? "Cette adresse n'a pas l'air d'en être une. Vérifie."
              : res.status === 429   ? "Trop d'envois aujourd'hui. Réessaie demain, ou écris-moi."
              : e === "envoi non configure"
                                     ? "L'envoi par mail n'est pas encore branché. Écris-moi, je t'envoie le fichier."
                                     : "Le mail n'est pas parti. Réessaie dans un instant, ou écris-moi.", true);
          return;
        }
        retiens(champ.value.trim().toLowerCase());
        parle(res.j.deja
          ? "Un lien est déjà parti vers cette adresse il y a moins de dix minutes. Regarde tes mails."
          : "C'est envoyé à " + champ.value.trim() + ". Le lien reste valable une semaine. "
            + "S'il n'arrive pas, regarde dans les indésirables.");
        form.hidden = true; note.hidden = true; connu.hidden = true;
      }).catch(function(){
        parle("Le serveur n'a pas répondu. Réessaie dans un instant.", true);
      }).then(function(){
        btn.disabled = false; btn.textContent = avant;
      });
    });
  });

  /* ---- le titre et la pile suivent le défilement, à deux vitesses ----
     Rien n'est calculé pendant le défilement lui-même : on attend la frame
     suivante, sinon le navigateur rame. */
  var titre = document.getElementById("titre"),
      pile  = document.getElementById("pile"),
      calme = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  if((titre || pile) && !calme){
    var attend = false;
    var suivre = function(){
      var y = Math.min(window.pageYOffset || 0, 900);
      if(titre){
        /* tout le bloc glisse d'un bloc, sinon le titre vient manger le sous-titre */
        titre.style.transform = "translate3d(0," + (y * 0.18).toFixed(1) + "px,0)";
        titre.style.opacity = Math.max(0, 1 - y / 620).toFixed(3);
      }
      if(pile) pile.style.transform = "translate3d(0," + (y * -0.06).toFixed(1) + "px,0)";
      attend = false;
    };
    window.addEventListener("scroll", function(){
      if(attend) return;
      attend = true;
      window.requestAnimationFrame(suivre);
    }, { passive:true });
    suivre();
  }

  /* ---- les pièces : chaque pastille change la photo et la couleur de la page ---- */
  Array.prototype.forEach.call(document.querySelectorAll(".prod"), function(sec){
    var img = sec.querySelector(".shot img"), pastilles = sec.querySelectorAll(".room");
    if(!img || !pastilles.length) return;
    Array.prototype.forEach.call(pastilles, function(c){
      var pre = new Image(); pre.src = c.getAttribute("data-shot");   /* pas de clignotement au premier clic */
      c.addEventListener("click", function(){
        img.src = c.getAttribute("data-shot");
        img.alt = c.getAttribute("data-alt");
        var couleur = c.getAttribute("data-piece");
        if(couleur) sec.style.setProperty("--piece", couleur);
        Array.prototype.forEach.call(pastilles, function(o){ o.setAttribute("aria-pressed", String(o === c)) });
      });
    });
  });

})();
