#!/usr/bin/env python3
"""Play Store images from the app renders: python3 tool/store/make_listing.py

Run `flutter test tool/store/screens_test.dart` first.
Writes tool/store/build/listing/.
"""
import html
import sys
from pathlib import Path

sys.path.insert(0, str(next(p / 'tool' for p in Path(__file__).resolve().parents if (p / 'tool/store_kit.py').is_file())))
import store_kit as kit  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
BUILD = ROOT / 'tool/store/build'
SCREENS = BUILD / 'screens'
PAGES = BUILD / 'pages'
OUT = BUILD / 'listing'
ICON = OUT / 'icon-512.png'
LOGO = ROOT / 'brand/logo-color.svg'

NAME = 'Tincan'
TAGLINE = 'Private chat, straight between devices. No account, no phone number, no ads.'
TEAL, NAVY, DEEP, ORANGE = '#137C7A', '#1E2433', '#141823', '#F08B3E'
GROUND, GROUND2 = '#F6F3EE', '#E7EFEC'

PHONE = [
    ('thread', 'Chat straight<br>to your friends', 'Texts, photos, videos and reactions.'),
    ('chats', 'No account,<br>no phone number', 'Your Tincan ID is all anyone needs.'),
    ('new-chat', 'Connect with<br>a QR code', 'Share your ID, or scan theirs.'),
    ('requests', 'You choose<br>who can write', 'Accept, ignore or block every request.'),
    ('setup', 'Locked on<br>your device', 'Your chats are stored encrypted.'),
    ('thread-dark', 'Easy on<br>the eyes', 'Light and dark, as your system is set.'),
    ('profile', 'Your profile,<br>for your contacts', 'Name, status and picture, nothing more.'),
    (None, 'Private<br>by design', None),
]
FACTS = [
    ('lock', 'End-to-end encrypted'),
    ('person_off', 'No account, no sign-up'),
    ('wifi', 'Direct between devices when the network allows'),
    ('block', 'No ads, no tracking, no analytics'),
    ('desktop', 'On Android and Linux'),
]
TABLET = [
    ('tablet-thread', 'Your chats and the conversation, side by side'),
    ('tablet-new-chat', 'Start a conversation with a QR code'),
    ('tablet-dark', 'Light or dark, as you like it'),
]
FEATURE = ('chats-dark', 'thread')

BASE_CSS = (kit.font_face('Schibsted', ROOT / 'assets/fonts/SchibstedGrotesk.ttf') + kit.base_css('Schibsted')
            + '.blob{position:absolute;border-radius:50%;filter:blur(2px)}' + kit.phone_css())

def page(name, w, h, body, css=''):
    return kit.page(PAGES / f'{name}.html', w, h, body, BASE_CSS + css)

def frame(key, x, y, width, sb_h, sb_font, cam, height, rotate=0):
    return kit.phone(SCREENS / f'{key}.png', x, y, width, sb_h, sb_font, cam, height, rotate, ink='auto')

def background(dark):
    if dark:
        return (f'<div style="position:absolute;inset:0;background:radial-gradient(120% 80% at 50% 0%,{NAVY} 0%,{DEEP} 70%)"></div>'
                f'<div class="blob" style="width:900px;height:900px;left:-420px;bottom:-520px;background:{TEAL};opacity:.25"></div>'
                f'<div class="blob" style="width:600px;height:600px;right:-300px;top:260px;background:{ORANGE};opacity:.10"></div>')
    return (f'<div style="position:absolute;inset:0;background:radial-gradient(120% 80% at 50% 0%,#FFFFFF 0%,{GROUND} 60%,{GROUND2} 100%)"></div>'
            f'<div class="blob" style="width:900px;height:900px;left:-420px;bottom:-520px;background:{TEAL};opacity:.08"></div>'
            f'<div class="blob" style="width:600px;height:600px;right:-300px;top:260px;background:{ORANGE};opacity:.08"></div>')


def heading(title, fg, sub=None, sub_fg=None):
    sub_html = f'<p style="margin-top:30px;font-size:42px;line-height:1.3;color:{sub_fg}">{html.escape(sub)}</p>' if sub else ''
    return f'''<div style="position:absolute;left:0;right:0;top:118px;text-align:center;padding:0 60px">
  <div style="width:84px;height:10px;border-radius:5px;background:{ORANGE};margin:0 auto 40px"></div>
  <h1 style="font-size:88px;line-height:1.06;font-weight:700;color:{fg};letter-spacing:-1px">{title}</h1>{sub_html}
</div>'''


def phone_shot(i, key, title, sub, dark):
    fg, sub_fg = ('#FFFFFF', 'rgba(255,255,255,.82)') if dark else (NAVY, '#4A5262')
    # The 1080x2340 render in an 800 px wide screen; its status bar is 24 dp = 63 px.
    screen_w = 800
    k = screen_w / 1080
    body = (background(dark) + heading(title, fg, sub, sub_fg)
            + frame(key, (1080 - screen_w - 44) // 2, 500, screen_w + 44, 63 * k, 34 * k + 8, 34 * k, 2340 * k + 44))
    return page(f'phone-{i}', 1080, 1920, body)


def facts_shot(i, title):
    rows = ''.join(
        f'''<div style="display:flex;align-items:center;gap:38px;padding:34px 0;border-bottom:2px solid rgba(255,255,255,.14)">
<div style="flex:none;width:112px;height:112px;border-radius:32px;background:rgba(255,255,255,.12);display:grid;place-items:center">
<svg viewBox="0 0 24 24" style="width:60px;height:60px;fill:#FFFFFF"><path d="{kit.ICONS[icon]}"/></svg></div>
<div style="font-size:48px;line-height:1.2;font-weight:700;color:#FFFFFF">{html.escape(text)}</div></div>'''
        for icon, text in FACTS)
    body = f'''{background(True)}{heading(title, '#FFFFFF')}
<div style="position:absolute;left:96px;right:96px;top:520px">{rows}</div>
<div style="position:absolute;left:0;right:0;bottom:130px;display:flex;justify-content:center;align-items:center;gap:28px">
  <img src="{ICON.as_uri()}" style="width:110px;height:110px;border-radius:26px">
  <span style="font-size:52px;font-weight:700;color:#FFFFFF">{NAME}</span>
</div>'''
    return page(f'phone-{i}', 1080, 1920, body)


def tablet_shot(i, key, title):
    # The 2560x1600 render shown 1600 px wide.
    k = 1600 / 2560
    shot = SCREENS / f'{key}.png'
    body = f'''
<div style="position:absolute;inset:0;background:radial-gradient(90% 120% at 0% 0%,{TEAL} 0%,{NAVY} 60%,{DEEP} 100%)"></div>
<div class="blob" style="width:900px;height:900px;left:-380px;bottom:-560px;background:#FFFFFF;opacity:.07"></div>
<div style="position:absolute;left:0;right:0;top:64px;text-align:center">
  <h1 style="font-size:64px;font-weight:700;color:#FFFFFF;letter-spacing:-.5px">{html.escape(title)}</h1>
</div>
<div class="phone" style="left:{(1920 - 1600 - 36) // 2}px;top:190px;width:{1600 + 36}px;height:{1600 * k + 36}px;border-radius:52px;padding:18px;--sbh:{48 * k}px;--sbf:{30 * k + 6}px;--cam:{22 * k}px">
  <div class="glass" style="border-radius:36px">{kit.status_bar(kit.ink_for(shot))}<img src="{shot.as_uri()}"></div>
</div>'''
    return page(f'tablet-{i}', 1920, 1080, body)


def feature_graphic():
    k = 250 / 1080
    back, front = FEATURE
    phones = (frame(back, 630, 78, 270, 63 * k, 34 * k + 4, 30 * k, 2340 * k + 20, rotate=-6)
              + frame(front, 790, 48, 270, 63 * k, 34 * k + 4, 30 * k, 2340 * k + 20, rotate=5))
    body = f'''
<div style="position:absolute;inset:0;background:radial-gradient(110% 140% at 0% 0%,{TEAL} 0%,{NAVY} 65%,{DEEP} 100%)"></div>
<div class="blob" style="width:620px;height:620px;left:560px;top:-90px;background:{ORANGE};opacity:.12"></div>
{phones}
<div style="position:absolute;left:64px;top:0;bottom:0;width:540px;display:flex;flex-direction:column;justify-content:center">
  <div style="display:flex;align-items:center;gap:22px">
    <img src="{ICON.as_uri()}" style="width:84px;height:84px;border-radius:20px">
    <span style="font-size:56px;font-weight:700;color:#FFFFFF;letter-spacing:-.5px">{NAME}</span>
  </div>
  <p style="margin-top:28px;font-size:30px;line-height:1.3;color:rgba(255,255,255,.9)">{html.escape(TAGLINE)}</p>
</div>'''
    css = '.phone{border-radius:44px!important;padding:10px!important}.phone .glass{border-radius:34px!important}.status{padding:0 22px}'
    return page('feature', 1024, 500, body, css)


def icon_page():
    # The logo's tile sits 16 px inside its 256 box; Play masks the corners itself, so the tile goes full bleed.
    size = 512 * 256 / 224
    off = (size - 512) / 2
    return page('icon', 512, 512, f'<div style="position:relative;background:{TEAL};width:512px;height:512px;overflow:hidden">'
                f'<img src="{LOGO.as_uri()}" style="position:absolute;left:-{off}px;top:-{off}px;width:{size}px;height:{size}px"></div>')


def main():
    needed = [k for k, *_ in PHONE if k] + [k for k, _ in TABLET] + list(FEATURE)
    kit.need(SCREENS, needed)
    OUT.mkdir(parents=True, exist_ok=True)
    kit.render(icon_page(), ICON, 512, 512)
    for i, (key, title, sub) in enumerate(PHONE, 1):
        p = facts_shot(i, title) if key is None else phone_shot(i, key, title, sub, dark=i % 2 == 0)
        kit.render(p, OUT / f'phone-{i}.png', 1080, 1920)
    for i, (key, title) in enumerate(TABLET, 1):
        kit.render(tablet_shot(i, key, title), OUT / f'tablet-{i}.png', 1920, 1080)
    kit.render(feature_graphic(), OUT / 'feature-graphic.png', 1024, 500)
    print(f'Wrote {OUT}')


if __name__ == '__main__':
    main()
