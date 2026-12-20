"""Small vector symbols drawn on a shared 48-unit grid for the profile map."""


def bars(points, color, width=3):
    return f'<path d="{points}" stroke="{color}" stroke-width="{width}" fill="none"/>'


def circles(points, color, radius=2.5):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{color}"/>' for x,y in points)


def shield(color, side, letters):
    return f"""
    <path d="M5 3H43L39 40L24 45L9 40Z" fill="{color}"/>
    <path d="M24 6H39L36 38L24 42Z" fill="{side}"/>
    <path d="{letters}" fill="#fff5ec"/>
    <path class="glint" d="M12 5H26" stroke="#fff" stroke-width="2"/>
    """


def symbols():
    icons = {}
    snake = "M11 13V8Q11 3 16 3H30Q35 3 35 9V18Q35 23 30 23H17Q9 23 9 30V34H7Q2 34 2 27V21Q2 15 8 15H24V13Z"
    icons["Python"] = f"""
      <path d="{snake}" fill="#55abea"/>
      <path d="{snake}" fill="#ffd356" transform="rotate(180 24 24)"/>
      <g class="blink">{circles([(17,8),(31,40)],"#181535",1.9)}</g>"""
    icons["C++"] = """
      <path d="M24 1L45 13V35L24 47L3 35V13Z" fill="#6daaf3"/>
      <path d="M3 35L24 23L45 35L24 47Z" fill="#2865c1"/>
      <path d="M45 13V35L24 23Z" fill="#19458f"/>
      <path d="M33 17A12 12 0 1 0 33 31" fill="none" stroke="white" stroke-width="6"/>
      <path class="glint" d="M28 24H35M31.5 20.5V27.5M37 24H44M40.5 20.5V27.5" stroke="white" stroke-width="2"/>"""
    icons["JavaScript"] = """
      <rect x="4" y="4" width="40" height="40" rx="4" fill="#ffe05e"/>
      <path d="M22 21V33Q22 40 14 37L12 34M38 25Q36 20 30 23Q25 27 33 30Q41 33 37 37Q31 41 27 35"
            fill="none" stroke="#211536" stroke-width="3.6"/>
      <path d="M9 11H20" stroke="#261742" stroke-width="3" class="cursor"/>"""
    icons["SQL"] = """
      <path d="M6 11V37C6 48 42 48 42 37V11" fill="#5074d4"/>
      <path d="M26 15V44Q42 43 42 37V11Z" fill="#3851a1"/>
      <ellipse cx="24" cy="11" rx="18" ry="7.5" fill="#6fe2f4"/>
      <path d="M6 21C6 31 42 31 42 21M6 30C6 40 42 40 42 30" fill="none" stroke="#8bebff" stroke-width="2.5"/>
      <g class="glint">""" + circles([(35,21),(35,30),(35,39)],"#ffe89e",1.8) + "</g>"
    icons["HTML5"] = shield("#ed582d","#ff8546",
        "M12 10H36L35 15H18L19 21H35L33 35L24 38L15 35L14 28H19L20 31L24 33L29 31L30 26H14Z")
    icons["CSS3"] = shield("#2f74db","#45b7ff",
        "M12 10H36L33 35L24 38L15 35L14 28H19L20 31L24 33L29 31L30 25H18L17 20H30L31 15H13Z")

    icons["PyTorch"] = """
      <path d="M24 3V11L14 21A13 13 0 1 0 34 21L38 17A18.5 18.5 0 1 1 10 17Z" fill="#ff704e"/>
      <circle cx="33" cy="11" r="3.6" fill="#ff9665" class="rise"/>
      <path class="glint" d="M9 29Q11 39 21 42" fill="none" stroke="#ffd48a" stroke-width="2"/>"""
    icons["TensorFlow"] = """
      <path fill="#ffb538" d="M3 14L23 3L44 14V24L28 15V43L23 46L18 43V15L3 24Z"/>
      <path fill="#ff8631" d="M23 3L44 14V24L28 15V43L23 46Z"/>
      <path fill="#ff6727" d="M28 20L38 26V36L28 30Z"/>
      <path class="glint" d="M4 14L23 4L42 14" fill="none" stroke="#ffe89f" stroke-width="2"/>"""
    icons["scikit-learn"] = """
      <ellipse cx="13" cy="29" rx="11" ry="15" transform="rotate(-38 13 29)" fill="#57c5e4"/>
      <ellipse cx="30" cy="21" rx="13" ry="20" transform="rotate(42 30 21)" fill="#ffad49"/>
      <path d="M7 37L16 27L24 30L38 13" fill="none" stroke="#241934" stroke-width="3"/>
      <g class="glint">""" + circles([(7,37),(16,27),(24,30),(38,13)],"#fff8da",2.9) + "</g>"
    icons["BERT"] = """
      <path d="M24 6V14M4 21H44V32H4Z" stroke="#8185ff" stroke-width="4"/>
      <circle cx="24" cy="6" r="3.5" fill="#ffbda1" class="glint"/>
      <rect x="6" y="11" width="36" height="31" rx="7" fill="#a9a3ff"/>
      <rect x="10" y="16" width="28" height="19" rx="5" fill="#272152"/>
      <path class="blink" d="M18 22V29M30 22V29" stroke="#83ffee" stroke-width="4"/>
      <path d="M20 38H28" stroke="#44306e" stroke-width="2"/>"""
    icons["ONNX"] = """
      <g class="spin" fill="none" stroke="#bcddff" stroke-width="2">
        <circle cx="24" cy="24" r="19"/>
        <path d="M24 5L41 33H7ZM24 43L7 15H41Z"/>
        """ + circles([(24,5),(41,33),(7,33),(24,43),(7,15),(41,15)],"#8dc1ff") + "</g>"
    icons["XGBoost"] = """
      <path d="M24 9V16H11V26M24 16H37V26M11 24V32H4V40M11 32H18V40M37 24V32H30V40M37 32H44V40"
       stroke="#56b9af" stroke-width="3" fill="none"/>
       """ + circles([(24,8)],"#ffc984",6) + circles([(11,23),(37,23)],"#62dbac",5) + (
        '<g class="glint">'+circles([(4,40),(18,40),(30,40),(44,40)],"#acffce",3.8)+"</g>")

    icons["NumPy"] = """
      <path d="M3 13L24 2L45 13L24 24Z" fill="#71cdf5"/>
      <path d="M3 13L24 24V46L3 34Z" fill="#4479c1"/>
      <path d="M45 13L24 24V46L45 34Z" fill="#52acd9"/>
      """ + bars("M24 46V24L3 13M24 24L45 13M13 7L34.5 18.5V40M35 7L13.5 18.5V40M3 23L24 35L45 23","#1b2149",2.6) + """
      <path class="glint" d="M14 7.5L24 2L34 7.5L24 12.5Z" fill="#cefcff"/>"""
    icons["pandas"] = """
      <path d="M9 11V35M39 13V37" stroke="#918bff" stroke-width="5"/>
      <path d="M19 3V20M19 29V40M29 8V19M29 28V45" stroke="#dedaff" stroke-width="6"/>
      <path class="glint" d="M19 22V27" stroke="#ffda55" stroke-width="6"/>
      <path class="glint late" d="M29 21V26" stroke="#ff759a" stroke-width="6"/>"""
    icons["DuckDB"] = """
      <circle cx="24" cy="24" r="22" fill="#0d0b1e" stroke="#625777" stroke-width="1.5"/>
      <circle cx="19" cy="24" r="12" fill="#ffdc49"/>
      <rect class="glint" x="33" y="19" width="10" height="10" rx="4" fill="#ffdc49"/>"""
    icons["FastAPI"] = """
      <circle cx="24" cy="24" r="21" fill="#16baa3"/>
      <path class="bolt" d="M28 5L11 27H22L19 43L37 19H26Z" fill="#e8fff9"/>"""
    icons["Flask"] = """
      <path d="M17 7H31M20 8V21L7 39L9 42H39L41 39L28 21V8" fill="none" stroke="#dce5ff" stroke-width="3"/>
      <path d="M18 28Q22 25 30 28L37 39H11Z" fill="#9c7eff"/>
      <g class="rise">""" + circles([(24,15),(21,27),(28,32)],"#e3bbff",2) + "</g>"
    icons["Streamlit"] = """
      <path d="M4 15L24 25L44 15L36 37H12Z" fill="#ff6e60"/>
      <path d="M12 37L24 9L36 37Z" fill="#ffa66b"/>
      <path d="M4 15L36 37H12Z" fill="#ff435c"/>
      <path class="glint" d="M44 15L12 37H36Z" fill="#ff294a"/>"""

    icons["VS Code"] = """
      <path d="M4 15L9 11L32 29V5L43 9V39L32 44L9 22Z" fill="#48aeef"/>
      <path d="M4 33L9 37L38 13L32 5L4 33Z" fill="#2687da"/>
      <path d="M32 5L43 9V39L32 44Z" fill="#63cbfa"/>
      <path d="M9 17L2 24L9 31" stroke="#b1f3ff" stroke-width="2" fill="none" class="glint"/>"""
    icons["Git"] = """
      <path d="M2 24L24 2L46 24L24 46Z" fill="#ff694d"/>
      """ + bars("M16 10L34 28M23 17V35","#21173e",3.5) + circles(
          [(23,17),(23,34),(34,28)],"#21173e",4) + """
      <circle cx="34" cy="28" r="2" fill="#ffefb4" class="glint"/>"""
    icons["Jupyter"] = """
      <path d="M5 20C7 2 41 2 43 20C34 10 14 10 5 20ZM5 28C7 46 41 46 43 28C34 38 14 38 5 28Z" fill="#ff9134"/>
      <g class="spin">""" + circles([(7,10),(35,6),(14,42)],"#d6dbf4",3) + "</g>"
    icons["Colab"] = """
      <path d="M22 15A12 12 0 1 0 22 33" fill="none" stroke="#ffb622" stroke-width="6.5"/>
      <circle cx="32" cy="24" r="12" fill="none" stroke="#ff8d17" stroke-width="6.5"/>
      <path d="M24 15A12 12 0 0 1 41 32M7 33A12 12 0 0 1 8 14" fill="none" stroke="#ffda55" stroke-width="6.5" class="glint"/>"""
    boxes = ''.join(f'<rect x="{4+7*j}" y="{19-7*i}" width="6" height="6" fill="#56cbfd"/>'
                    for i,row in enumerate([range(5),range(1,4),[3]]) for j in row)
    icons["Docker"] = f"""
      <g class="rise">{boxes}
      <path d="M2 26H37L40 23L46 24L42 29H39Q34 43 16 41Q4 40 2 26" fill="#2986eb"/>
      <path d="M5 31Q21 35 34 32Q25 43 13 39Z" fill="#60bbff"/></g>"""
    icons["GitHub Actions"] = """
      <circle cx="13" cy="14" r="10" fill="none" stroke="#70baff" stroke-width="3"/>
      <path d="M11 9L18 14L11 19Z" fill="#c0eeff"/>
      """ + bars("M13 24V31Q13 36 19 36H26M24 14H30","#70baff",3) + """
      <circle cx="35" cy="36" r="8" fill="#4ad6ae"/>
      <circle cx="38" cy="14" r="7" fill="#61afff"/>
      <path d="M31 36L34 39L40 33M35 14L37 16L41 12" fill="none" class="glint" stroke="#172541" stroke-width="2.4"/>"""
    return icons
