# Black Clover Dark — KRX_404 Edition (HyperOS / Redmi 14)

Thème complet **Black Clover** sombre & cramoisi conçu sur mesure pour **Xiaomi Redmi 14 (HyperOS)**, signé **`KRX_404`**, optimisé pour une **fluidité totale (zéro lag)** : seulement **~1,6 Mo**, aucune animation lourde, aucun service en arrière-plan.

## Un mot de l’auteur

Salut, c’est **Ricardo**, alias **`KRX_404`**.

J’ai créé ce thème pour **mon Xiaomi Redmi 14 sous HyperOS**. J’avais envie d’un téléphone vraiment sombre, inspiré de **Black Clover saison 2** : **Asta en True Devil Union** sur les fonds d’écran, le **Capitaine Yami Sukehiro** en fond discret dans WhatsApp et les applis système, et des **icônes 100 % dark / cramoisi**. Je voulais aussi que ça reste **ultra-léger, sans lag**.

Si tu as un Redmi 14 — ou un autre Xiaomi sous HyperOS — n’hésite pas à l’essayer. Tes retours m’intéressent vraiment : dis-moi ce qui marche, ce qui coince, et ce que tu aimerais voir ensuite.

---

## Contenu du thème

- **Écran de verrouillage (Asta — True Devil Union)** : fond sombre haute netteté avec l'aura anti-magie rouge cramoisi, signature `◆ KRX_404 ◆` en bas, sans icône d'empreinte à l'écran (adapté au capteur latéral du Redmi).
- **Écran d'accueil (Asta + Grimoire à 5 feuilles)** : haut contrasté et bas noir profond pour une lisibilité parfaite des icônes, badge discret `// KRX_404`.
- **Pack d'icônes 100 % sombre & cramoisi (36 icônes + masque universel)** : icônes `192x192` noir obsidienne mat à liseré rouge `#D91A2A` + `icon_mask` / `icon_border` / `transform_config.xml` pour habiller automatiquement toutes les autres applis.
- **Centre de contrôle & Paramètres HyperOS** : tuiles actives rouge cramoisi `#D91A2A`, fond obsidienne sombre, curseurs et interrupteurs assortis.
- **Fond discret Capitaine Yami Sukehiro** :
  - Intégré en filigrane très sombre derrière les applis système **Téléphone / Contacts** et **Messages**.
  - Version dédiée pour **WhatsApp** : [`assets/whatsapp/yami_sukehiro_whatsapp_dark.jpg`](assets/whatsapp/yami_sukehiro_whatsapp_dark.jpg).

---

## Fichiers prêts à installer

| Fichier | Usage |
|---|---|
| [`releases/BlackClover_KRX404_HyperOS_v1.0.mtz`](releases/BlackClover_KRX404_HyperOS_v1.0.mtz) | Paquet thème HyperOS complet (~1,6 Mo) |
| [`assets/whatsapp/yami_sukehiro_whatsapp_dark.jpg`](assets/whatsapp/yami_sukehiro_whatsapp_dark.jpg) | Fond de discussion WhatsApp Capitaine Yami Sukehiro |
| [`assets/wallpapers/default_lock_wallpaper.jpg`](assets/wallpapers/default_lock_wallpaper.jpg) | Fond écran de verrouillage (si tu veux l'appliquer seul) |
| [`assets/wallpapers/default_wallpaper.jpg`](assets/wallpapers/default_wallpaper.jpg) | Fond écran d'accueil (si tu veux l'appliquer seul) |

---

## Installation sur Xiaomi Redmi 14 (HyperOS)

### Option 1 — HyperOS Global (sans root) via Shizuku + HyperOS MTZ Studio / ChaoMe Theme Editor
Xiaomi a masqué le bouton d'import `.mtz` dans les versions récentes de l'appli *Thèmes* Global (`>= 3.0.6.8`). Sans root :
1. Installe **Shizuku** (Play Store / GitHub) et démarre-le via le **Débogage sans fil** (*Paramètres > Options développeur*).
2. Installe **HyperOS MTZ Studio** (ou **ChaoMe Theme Editor** sur Play Store) et autorise-le dans Shizuku.
3. Sélectionne `BlackClover_KRX404_HyperOS_v1.0.mtz` dans l'application, importe-le, puis ouvre l'appli **Thèmes > Mon compte > Thèmes** et clique sur **Appliquer** (ou *Personnaliser* pour choisir module par module : Icônes, Écran de verrouillage, Système).
> *Note HyperOS Global* : sur certaines builds Global non rootées, Xiaomi peut réinitialiser un thème hors-store après quelques heures ; il suffit de le réappliquer en un tap.

### Option 2 — HyperOS China ROM / Xiaomi.eu
1. Ouvre l'appli **Thèmes > Mon compte > Thèmes**.
2. Appuie sur **Importer**, sélectionne `BlackClover_KRX404_HyperOS_v1.0.mtz`, puis **Appliquer**.

### Option 3 — HyperOS Rooté (Magisk / KernelSU)
1. Active le module d'import local (ex. *Root MTZ Import* de HyperOS MTZ Studio ou un module Theme Manager patché).
2. Importe `BlackClover_KRX404_HyperOS_v1.0.mtz` directement dans l'appli **Thèmes** et applique-le de façon permanente.

### Appliquer le fond Capitaine Yami Sukehiro sur WhatsApp (2 clics)
1. Télécharge `assets/whatsapp/yami_sukehiro_whatsapp_dark.jpg` sur ton téléphone.
2. Ouvre **WhatsApp > Paramètres > Discussions > Fond d'écran > Modifier > Mes photos** et sélectionne l'image (ajuste la luminosité du fond si tu veux encore plus de contraste).

---

## Recompiler le thème après modification

```bash
pip install pillow
python3 scripts/build_mtz.py
```

Le fichier compilé est généré dans `releases/BlackClover_KRX404_HyperOS_v1.0.mtz` et vérifié automatiquement (`zipfile.testzip()`).

---

*Créé pour **KRX_404** — Black Clover HyperOS Dark Theme v1.0.0*
