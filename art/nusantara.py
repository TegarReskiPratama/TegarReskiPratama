"""Indonesia at seven pixel cells per degree, with the city of Malang marked.

The silhouette is a rasterized outline of Natural Earth's public-domain 1:50m
country polygons (https://www.naturalearthdata.com). The lettering, ship,
land textures, compass and marker are original pixel art.
"""

# Equirectangular grid in the SVG runs east and south from 95 E, 6 N.
# The city centroid comes from https://ungegn.un.org/dashboard/cities/details?id=2837
MALANG = (112.634, -7.977)
COAST = (
    "M15 5h-8v-1h-1v-1h-4v4h1v2h1v1h1v1h1v1h1v1h2v2h1v1h3v1h1v1h1v1h1v2h1v1h1v1h1v3h2v1h2v1h2v1h1"
    "v2h1v4h1v3h1v2h1v1h2v1h1v1h1v2h1v1h1v1h1v2h1v2h1v2h1v2h1v3h1v2h1v1h1v1h1v1h1v2h2v1h1v1h1v1h1"
    "v2h1v1h1v1h1v1h2v1h1v1h2v1h1v1h2v1h1v2h1v1h1v1h1v1h2v-1h-1v-1h2v1h3v-1h1v1h1v1h1v-1h1v-16h1"
    "v-3h-1v-2h-1v-1h-1v-1h-2v-1h-1v1h-2v1h-2v-1h1v-1h1v-2h-2v-2h-1v-5h-4v-1h-2v-1h-1v-2h2v-1h-2"
    "v-1h1v-1h1v-2h-1v-1h-1v-1h-1v1h-2v-3h-1v-1h1v-1h-2v1h-2v1h-1v-1h-1v-3h-1v-1h-2v-4h-1v1h-1v1"
    "h-1v-2h-1v-1h-2v2h-1v-1h-2v-2h-1v-1h-1v-1h-1v-2h-1v-1h-1v-1h-2v-1h-1v-1h-2v-1h-2v-2h-3v-3h-1"
    "v-1h-1v-2h-1v-1h-1v-1h-1v-1h-2v1h-1z"
    "M56 40h-1v-1h1z"
    "M52 36h2v1h-2z"
    "M8 23h-1v-1h-2v1h1v1h2z"
    "M8 25h2v-1h-2z"
    "M15 26v1h1v-1z"
    "M16 27v1h1v-1z"
    "M17 34v2h1v1h1v1h1v-4h-1v-1h-1v-1h-1v-1h-1v1h-1v1h1v1z"
    "M24 42h-1v1h1z"
    "M24 43v2h1v-2z"
    "M23 45v1h1v-1z"
    "M27 52v2h3v-1h-1v-2h-1v-2h-2v1h-1v1h1v1z"
    "M32 58h1v-2h-1z"
    "M36 63h1v2h1v-3h-1v-1h-1v-1h-1v2h1z"
    "M50 31v1h2v-1z"
    "M52 35v-2h-1v2z"
    "M50 79v1h1v-1z"
    "M58 34v1h1v-1z"
    "M56 35v1h1v-1z"
    "M58 36v1h1v-1z"
    "M57 37v1h1v-1z"
    "M63 34v1h1v-1z"
    "M68 34h-3v1h1v1h1v-1h1z"
    "M66 44h3v-1h-1v-2h-1v2h-1z"
    "M65 46h2v-1h-2z"
    "M78 19v1h1v-1z"
    "M75 21v1h1v-1z"
    "M71 56h1v1h4v2h1v1h-1v1h1v1h2v1h2v-1h1v-2h-1v-1h-2v-2h-1v-3h-1v-1h-4v2h-2z"
    "M74 89h-2v1h6v1h3v1h-1v2h7v1h2v1h4v1h1v-1h9v1h3v1h2v1h3v1h11v1h3v-1h4v1h2v1h4v1h2v-1h-1v-2h1"
    "v1h3v1h1v2h1v-2h2v-1h1v-1h-1v-1h-8v-3h-2v-1h-1v1h-7v-1h-1v-2h-1v-1h-1v-2h-5v-1h-5v-1h-1v-1h-2"
    "v2h-1v1h-1v1h-1v-1h-11v-1h-1v-2h-1v-1h-5v-1h-2v-1h-2v-1h-1v2h-2v-1h-4v-1h-1v1h-1v3h-1v1h-1z"
    "M71 88v1h1v-1z"
    "M94 14h-1v-1h-2v2h2v1h1z"
    "M97 35v4h1v1h1v1h1v1h-1v4h2v1h-1v1h2v1h-1v2h2v-2h1v1h1v6h1v5h1v2h1v-1h1v1h9v4h1v-1h1v-1h2v1h2"
    "v-1h1v-1h1v-1h1v1h1v1h1v-1h1v2h3v-1h1v1h3v5h2v-1h2v-1h3v-1h2v-1h1v3h2v-3h1v-1h-1v-1h-1v-2h1"
    "v-1h1v-2h1v-3h-1v-4h1v-1h1v-2h1v1h1v-1h1v-1h1v-1h2v-3h-1v-3h1v-4h1v-1h1v-1h1v-1h1v1h6v-1h-1"
    "v-1h-1v-1h-1v-1h-2v-1h-1v-1h-1v-1h-1v-2h1v-2h-1v-2h-1v-1h-1v-2h-2v-1h1v-1h-1v-1h1v-1h1v1h1v-2"
    "h-1v-1h-1v-2h-6v-1h-1v1h-1v-1h-1v1h-3v1h-1v6h-1v2h-2v4h-1v1h-2v2h1v1h-1v2h-1v1h-5v1h-4v-1h-2"
    "v-1h-5v1h-1v2h-2v1h-8v1h-2v-1h-1v-1h-1v-1h-2v-1h-1v-2h-1v-2h-1v1h-1v1h-1v2h-1v3z"
    "M148 66h-1v-1h1z"
    "M160 35v-1h1v1z"
    "M88 61v3h4v-1h1v-2h-1v-1h-3v1z"
    "M82 62v1h1v-1z"
    "M81 63v1h1v-1z"
    "M123 82v1h1v-1z"
    "M124 92h2v1h3v-1h3v-1h1v-1h-8v1h-1z"
    "M142 91h2v-1h-2z"
    "M146 104h5v-2h1v-2h-4v1h-1v1h1v1h-2z"
    "M157 100h3v1h2v2h-3v-1h-1v-1h-4v1h-1v2h-1v1h2v1h1v-1h4v-1h4v-1h1v1h3v-1h2v-1h-1v-2h-6v-1h-5z"
    "M160 13h-1v1h1z"
    "M158 18v1h1v-1z"
    "M173 42v4h1v1h-2v1h-1v3h-1v6h-1v3h-2v6h1v1h1v-1h2v2h1v8h-1v5h1v1h2v-1h4v-2h-1v-3h1v-11h-1v-3"
    "h1v-1h2v-1h1v1h1v5h-1v1h1v1h1v1h1v1h2v5h1v1h3v-1h-1v-1h1v-1h5v-2h-1v-1h-1v-1h-1v-1h-1v-3h1v-1"
    "h-1v-2h-1v-1h-1v-2h-1v-1h-1v-1h-1v-1h-2v-1h3v-1h2v-1h2v-1h1v-1h1v-1h1v-1h1v-1h2v1h2v-3h-4v1"
    "h-5v1h-1v1h-2v-1h-2v1h-1v1h-1v2h-3v-1h-1v-2h-2v-1h-1v-2h-1v-4h1v-2h1v-1h1v-1h2v1h18v1h5v-1h3"
    "v-1h1v-1h1v-1h1v-1h1v-2h1v-1h1v-1h-1v-1h-2v2h-2v1h-1v1h-1v1h-1v1h-6v-1h-2v1h-2v-1h-5v-1h-4v-1"
    "h-4v1h-1v2h-4v1h-1v2h-1v3z"
    "M168 99v1h1v-1z"
    "M171 103h1v-2h-1z"
    "M174 104h8v1h1v-1h6v-1h5v-1h2v-1h2v-1h-2v-1h-1v1h-1v1h-2v1h-2v-1h-2v1h-4v-1h-2v-1h-6v1h-2z"
    "M172 110v1h2v1h1v1h1v1h4v-1h1v-1h-1v-1h-1v-1h-2v-1h-1v-1h-1v-1h-1v1h-1v-1h-1v1h-4v2z"
    "M178 83v4h1v-4z"
    "M179 91v1h1v-1z"
    "M187 45v1h1v-1z"
    "M191 80h2v-2h1v-3h-2v3h-1z"
    "M189 80v-2h-1v2z"
    "M188 115v1h1v-1z"
    "M223 14v-4h-1v4z"
    "M214 16h-1v2h1z"
    "M197 52v1h1v-1h2v-1h-2v-1h-3v3h1v-1z"
    "M208 56v-1h4v-1h-4v-1h-1v1h-2v1h1v1z"
    "M200 53h-1v1h1z"
    "M201 55v1h1v-1z"
    "M215 55v1h1v-1z"
    "M213 55v1h1v-1z"
    "M217 56h-1v2h1z"
    "M218 66v1h1v1h2v1h2v-1h2v-1h1v-1h-1v-1h-1v-1h-1v-1h-2v1h-4v2z"
    "M196 72h1v-1h1v-1h-2z"
    "M193 82h2v-2h2v-2h-1v-3h1v-2h-2v5h-1v2h-1z"
    "M220 96h-4v1h5v-1h1v-1h-2z"
    "M206 101h4v-1h1v-1h-5z"
    "M201 99v1h1v-1z"
    "M205 100h-2v2h1v-1h1z"
    "M201 100h-2v1h-1v1h2v-1h1z"
    "M206 108h-4v1h-1v2h-1v1h1v1h-1v1h4v-1h3v-1h1v-1h1v-1h1v-4h1v-1h-3v1h-2z"
    "M199 115h-1v1h-1v1h-2v1h3v-1h1z"
    "M236 26v-2h-2v1h-1v3h1v-1h1v-1z"
    "M231 28v-1h-1v1z"
    "M228 32h-1v3h2v-1h1v-1h1v-4h-1v-1h-1v1h-1z"
    "M230 36h-2v3h1v5h1v1h1v-2h-1v-4h5v1h1v-2h-2v-1h-1v-1h1v-1h2v-4h-2v1h-2v2h-1v1h-1z"
    "M226 36v1h1v-1z"
    "M247 44h3v-1h1v1h2v1h1v-2h-1v-1h-5v1h-1z"
    "M227 46v2h1v-2h1v-1h-1v-1h-3v3h1v-1z"
    "M250 44v1h1v-1z"
    "M248 46h2v-1h-2z"
    "M231 47h1v-2h-1z"
    "M254 48v2h-1v1h-1v1h4v1h3v3h1v1h1v1h9v-1h2v2h-1v1h-2v-1h-3v1h-1v1h-6v1h1v1h2v1h2v1h1v3h-1v1h1"
    "v1h1v1h1v-1h2v-3h1v-1h1v1h1v1h1v1h3v1h2v1h1v1h1v1h6v1h2v1h3v1h4v1h2v1h2v1h1v1h1v2h1v1h1v2h1v2"
    "h1v1h1v1h1v1h-2v1h1v1h1v2h-5v1h-1v1h-1v2h-1v3h5v-1h1v1h2v-1h1v-1h1v-1h1v1h5v1h1v1h1v1h2v2h1v1"
    "h1v1h1v-16h-1v-3h1v-27h-2v-1h-4v-1h-5v-1h-2v-1h-2v-1h-2v-1h-3v-1h-1v-1h-2v1h-2v1h-2v3h-3v1h-3"
    "v2h-1v1h-1v1h-1v1h-1v1h-1v1h-1v1h-2v-1h-2v-2h-1v-3h-3v-2h-1v-5h1v-2h-1v-3h-1v-1h-5v-1h-2v-1"
    "h-3v-1h-1v1h-2v1h-2v1h-3v1z"
    "M278 69h1v1h-1z"
    "M308 94v1h-1v-1z"
    "M309 95v1h-1v-1z"
    "M305 99h1v1h-1z"
    "M306 98h1v1h-1z"
    "M307 97h1v1h-1z"
    "M272 63v1h-1v-1z"
    "M309 93h-1v-1h1z"
    "M229 47v1h1v-1z"
    "M249 47v1h1v-1z"
    "M250 51h2v-3h-2z"
    "M227 54h5v-1h-1v-1h-2v-1h-1v1h-1z"
    "M244 56h4v-2h-3v1h-1z"
    "M231 64h2v1h1v1h2v-1h3v1h3v-1h2v1h2v1h2v1h2v1h1v-3h-1v-1h-1v-1h-1v-1h-4v-1h-12v1h-1z"
    "M230 66h1v-2h-1z"
    "M231 68h2v-1h-2z"
    "M258 92v1h1v-1z"
    "M255 97v-1h1v-1h1v-3h-1v1h-1v1h-1v1h-1v3h1v-1z"
    "M226 95v1h1v-1z"
    "M242 97v1h2v-1z"
    "M251 99v1h1v-1z"
    "M230 99v1h1v-1z"
    "M267 80h-1v2h1z"
    "M266 82h-2v1h2z"
    "M276 90v-2h2v-8h-2v2h-1v2h-1v5h-1v1z"
    "M276 86h1v1h-1z"
    "M286 50h3v-1h-1v-1h-1v-1h-3v1h2z"
    "M279 49v1h1v-1z"
    "M287 53h-4v1h4z"
    "M287 54v1h6v-1z"
    "M275 56v1h1v-1z"
)

MOTION = """
@keyframes tide {0%,100%{opacity:.18}50%{opacity:.68}}
@keyframes ping {0%{transform:scale(.2);opacity:1}83%,100%{transform:scale(1.4);opacity:0}}
@keyframes sail {0%,100%{transform:translateX(-13px)}50%{transform:translateX(13px)}}
@keyframes bob {0%,100%{transform:translateY(-1px)}50%{transform:translateY(1px)}}
@media(prefers-reduced-motion:no-preference){
  .wave{animation:tide 3.8s infinite ease-in-out}
  .echo{animation:ping 3.2s infinite ease-out}
  .boat{animation:sail 24s infinite ease-in-out}
  .lift{animation:bob 2.3s infinite ease-in-out}
}
"""

WATER = """
<linearGradient id="ocean" x2=".75" y2="1">
  <stop stop-color="#2e1e52"/><stop offset=".5" stop-color="#12203f"/>
  <stop offset="1" stop-color="#1a2e51"/>
</linearGradient>
<radialGradient id="sun">
  <stop stop-color="#ffb359" stop-opacity=".45"/><stop offset="1" stop-color="#ff7559" stop-opacity="0"/>
</radialGradient>
<linearGradient id="forest" x2=".3" y2="1">
  <stop stop-color="#73e4b6"/><stop offset=".5" stop-color="#32b3a4"/>
  <stop offset="1" stop-color="#2887a1"/>
</linearGradient>
<pattern id="trees" width="24" height="15" patternUnits="userSpaceOnUse">
  <path fill="#126583" opacity=".64" d="M3 2h1v1h1v1H2V3h1zM11 7h1v1h1v2h-3V8h1zM21 3h2v1h-2zM17 12h1v1h-1zM5 13h2v1H5z"/>
  <path fill="#bbf6ab" opacity=".5" d="M3 1h1v1H3zM11 6h1v1h-1zM17 8h2v1h-2zM7 4h2v1H7zM2 9h2v1H2zM19 1h1v1h-1z"/>
</pattern>
<pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse">
  <path d="M0 28V0H28" fill="none" stroke="#83b4e3" stroke-width=".5" opacity=".31"/>
  <path d="M0 0H1V1H0zM27 0h1v1h-1zM0 27h1v1H0zM27 27h1v1h-1z" fill="#93beea" opacity=".26"/>
</pattern>
<pattern id="ripples" width="93" height="54" patternUnits="userSpaceOnUse">
  <path class="wave" fill="#75c5d2" opacity=".4" d="M8 13h3v-1h3v1h3v1H8zM52 18h2v1h-2zM37 37h4v-1h3v1h3v1H37zM72 45h2v1h-2z"/>
  <path class="wave" style="animation-delay:-2s" fill="#9b99f7" opacity=".4" d="M26 9h3v1h-3zM65 26h2v-1h4v1h2v1h-8zM12 45h4v1h-4zM85 7h3v1h-3z"/>
</pattern>
<path id="star" d="M0 -5v10M-4 0h8" stroke="#ffe6af" stroke-width="1.3"/>
<g id="peak">
  <path fill="#165974" d="M-6 1h1v-2h2v-2h1v-2h2v2h2v2h1v-1h2v2h1v1h1v1H-6z"/>
  <path fill="#52cab3" d="M-5 0h1v-1h1v-2h2v3zM1 1h2v-2h1v2z"/>
  <path fill="#cbffe3" d="M-3 -2h1v-2h1v-1h1v1h1v2h-2v1h-2zM3 -2h1v1H3z"/>
</g>
"""

SHIP = """
<g class="boat"><g class="lift">
  <path fill="#ffb174" d="M-12 0h25v2h-2v2H-9V2h-3z"/>
  <path fill="#ad5c65" d="M-9 3h20v1H9v1H-7V4h-2z"/>
  <path fill="#fff0d1" d="M0 -16h1V0H0zM-2 -13v11h-9v-1h2v-2h2v-2h2v-3h1v-3z"/>
  <path fill="#ffc789" d="M2 -12h1v3h2v3h2v2h2v2H2z"/>
  <path fill="#ff7876" d="M1 -16h7v3H1z"/>
  <path fill="#fff" d="M1 -14.5h7v1.5H1z"/>
</g>
<path class="wave" fill="#95ede3" d="M-10 6H9v1h-19zM-17 7h4v1h-4zM-6 9h8v1h-8z"/>
</g>
"""

COMPASS = """
<g fill="none" stroke="#a7c4f3" opacity=".56">
  <circle r="20" stroke-width=".6"/>
  <path d="M-14 -14l28 28m0 -28l-28 28M-24 0h48M0 -24v48" stroke-width=".9"/>
</g>
<path fill="#8ba2df" d="M-24 0l20 -4l4 -20l4 20l20 4l-20 4l-4 20l-4 -20z"/>
<path fill="#d3eaff" d="M-24 0h24v24l-4 -20zM0 0h24L4 -4L0 -24z"/>
<path fill="#ff9a68" d="M0 -26l5 26h-10z"/><path fill="#ffdaa0" d="M0 -26V0H-5z"/>
<circle r="3.4" fill="#1a2446"/><circle r="1.7" fill="#fff2d6"/>
<path fill="none" stroke="#fff6db" stroke-width="1.8" d="M-3 -32v-8l6 8v-8"/>
"""

MARKER = """
<circle r="30" fill="url(#sun)"/>
<g class="echo" fill="none" stroke="#ffba69" opacity=".38"><circle r="20" stroke-width="1.5"/></g>
<g class="echo" style="animation-delay:-1.6s" fill="none" stroke="#ffe198" opacity=".56"><circle r="12"/></g>
<circle r="5" fill="#421f49"/><circle r="3.4" fill="#fff3b5"/>
<g class="lift">
  <path fill="#481b42" d="M-6 -31H6v2h4v3h2v11h-3v3H6v3H3v4h-6v-4h-3v-3h-3v-3h-3v-11h2v-3h4z"/>
  <path fill="#ff915e" d="M-5 -29H5v2h3v3h2v8H7v3H4v3H1v3h-2v-3h-3v-3h-3v-3h-3v-8h2v-3h3z"/>
  <path fill="#ffd47b" d="M-5 -29H5v2h3v3h2v4H7v3H4v2h-11v-1h-3v-8h2v-3h3z"/>
  <path fill="#fff2c4" d="M-5 -27h4v2h-4v2h-3v-2h3z"/>
  <circle cy="-21" r="4.5" fill="#492440"/>
</g>
"""

# Block lettering to match the signs in the sunset and café scenes.
MALANG_SIGN = """
<g fill="#fff0c7" fill-rule="evenodd" stroke="#fff0c7" stroke-width=".24">
  <path d="M0 7V0h1v1h1v1h1V1h1V0h1v7H4V2H3v2H2V2H1v5z"/>
  <path id="a" d="M7 7V1h1V0h3v1h1v6h-1V4H8v3zM8 1v2h3V1z"/>
  <path d="M14 0h1v6h4v1h-5z"/>
  <use href="#a" x="14"/>
  <path d="M28 7V0h1v1h1v2h1v1h1V0h1v7h-1V6h-1V4h-1V3h-1v4z"/>
  <path d="M36 0h4v1h-4v5h3V4h-1V3h2v3h-1v1h-3V6h-1V1h1z"/>
</g>
"""


def draw(width, animated=True):
    """Return a standalone SVG with no font, script or network dependencies."""
    small = width < 600
    height, scale, top = (211, 1.22, 16) if small else (340, 2.5, 20)
    left = (width - 46*7*scale)/2
    mx = round(left+(MALANG[0]-95)*7*scale)
    my = round(top+(6-MALANG[1])*7*scale)
    tx, ty, textsize, end = (20, 149, 15, 136) if small else (48, 229, 22, 277)
    star_scale = .73 if small else 1.16
    icon_scale = .85 if small else 1.45
    # The leader bends below the coast of Java to keep the island visible.
    knee = ty+(11 if small else 59)
    bend = mx - (knee-my)
    shapes = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">',
        '<title>Malang, East Java, Indonesia</title>',
        f'<style>{MOTION}</style>' if animated else '',
        '<defs>', WATER, f'<path id="land" d="{COAST}"/>', '</defs>',
        '<rect width="100%" height="100%" fill="url(#ocean)"/>',
        f'<g transform="translate({left:.2f} {top}) scale({scale})">',
        '<g shape-rendering="crispEdges">',
        '<path d="M-48 -22h420v182H-48z" fill="url(#grid)"/>',
        '<path d="M-48 -22h420v182H-48z" fill="url(#ripples)"/>',
        '<use href="#land" fill="#234777" stroke="#30629c" stroke-width="4" opacity=".46"/>',
        '<use href="#land" fill="#12274d" stroke="#12274d" stroke-width="1.5" y="2"/>',
        '<use href="#land" fill="#15708a" y="1.5"/>',
        '<use href="#land" fill="url(#forest)" stroke="#8effd5" stroke-width=".85"/>',
        '<use href="#land" fill="url(#trees)"/>',
        '<use href="#peak" x="34" y="36"/><use href="#peak" x="53" y="54"/>',
        '<use href="#peak" x="121" y="50"/><use href="#peak" x="141" y="44"/>',
        '<use href="#peak" x="298" y="68"/><use href="#peak" x="309" y="72"/>',
        '</g>',
        f'<g transform="translate(112 16) scale({1.1 if small else .92})">{SHIP}</g>',
        '</g>',
        f'<g transform="translate({width-(43 if small else 76)} {50 if small else 85}) scale({star_scale})">{COMPASS}</g>',
    ]
    for index, (x, y) in enumerate([(14, 62), (60, 6), (81, 27), (179, 8), (261, 22), (237, 86), (288, 110)]):
        delay = round(-index*.87, 2)
        shapes.append(f'<use href="#star" class="wave" x="{left+x*scale:.2f}" y="{top+y*scale:.2f}" style="animation-delay:{delay}s"/>')
    shapes.extend([
        f'<path d="M{mx} {my}L{bend} {knee}H{end}" stroke="#ffbc78" stroke-width="1.8" fill="none"/>',
        f'<rect width="5" height="5" x="{end-2.5}" y="{knee-2.5}" fill="#ffcd8a"/>',
        f'<g transform="translate({mx} {my}) scale({icon_scale})">{MARKER}</g>',
        f'<g transform="translate({tx} {ty}) scale({2.55 if small else 4.8})">{MALANG_SIGN}</g>',
        f'<text x="{tx}" y="{ty+(43 if small else 66)}" fill="#d8e4ff" font-size="{textsize}" font-weight="600" font-family="Segoe UI,Arial,sans-serif">East Java, Indonesia</text>',
        '</svg>',
    ])
    return '\n'.join(shapes) + '\n'
