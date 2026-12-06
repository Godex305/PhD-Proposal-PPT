from manim import *
import numpy as np
from manim_slides import Slide

config.pixel_width = 3840
config.pixel_height = 2160
config.frame_width = 16
config.frame_height = 9
ManimSlideScene = Slide



primary_text = "#CCD4D0"

class HypotrochoidGears(ManimSlideScene):
    def construct(self):
        curve_equations = [
            (
                r"$\mathbb{H}$ypocycloid",
                r"\begin{aligned}"
                r"x(\theta) &= (R-r)\cos\theta"
                r"+r\cos\left(\frac{R-r}{r}\theta\right)\\"
                r"y(\theta) &= (R-r)\sin\theta"
                r"-r\sin\left(\frac{R-r}{r}\theta\right)"
                r"\end{aligned}",
            ),
            (
                r"$\mathbb{H}$ypotrochoid",
                r"\begin{aligned}"
                r"x(\theta) &= (R-r)\cos\theta"
                r"+d\cos\left(\frac{R-r}{r}\theta\right)\\"
                r"y(\theta) &= (R-r)\sin\theta"
                r"-d\sin\left(\frac{R-r}{r}\theta\right)"
                r"\end{aligned}",
            ),
            (
                r"$\mathbb{E}$picycloid",
                r"\begin{aligned}"
                r"x(\theta) &= (R+r)\cos\theta"
                r"-r\cos\left(\frac{R+r}{r}\theta\right)\\"
                r"y(\theta) &= (R+r)\sin\theta"
                r"-r\sin\left(\frac{R+r}{r}\theta\right)"
                r"\end{aligned}",
            ),
            (
                r"$\mathbb{E}$pitrochoid",
                r"\begin{aligned}"
                r"x(\theta) &= (R+r)\cos\theta"
                r"-d\cos\left(\frac{R+r}{r}\theta\right)\\"
                r"y(\theta) &= (R+r)\sin\theta"
                r"-d\sin\left(\frac{R+r}{r}\theta\right)"
                r"\end{aligned}",
            ),
        ]

        def make_equation_group(name, equation):
            title = Tex(name).set_color_by_gradient(YELLOW, BLUE).scale(1.5)
            formula = MathTex(equation).set_color(primary_text).scale(0.9)
            formula_box = SurroundingRectangle(
                formula,
                color=BLUE_B,
                buff=0.45,
                corner_radius=0.15,
                stroke_width=2,
            )
            boxed_formula = VGroup(formula_box, formula)
            equation_group = VGroup(title, boxed_formula).arrange(
                DOWN, buff=0.65
            )
            fit_scale = min(
                1.0,
                14.0 / equation_group.width,
                5.5 / equation_group.height,
            )
            return equation_group.scale(fit_scale).move_to(ORIGIN)

        name, equation = curve_equations[0]
        current_group = make_equation_group(name, equation)
        self.next_slide()
        self.play(FadeIn(current_group, shift=DOWN), run_time=0.8)

        for name, equation in curve_equations[1:]:
            next_group = make_equation_group(name, equation)
            self.next_slide()
            self.play(Transform(current_group, next_group), run_time=0.8)
        