from manim import *
from manim_slides import Slide


config.pixel_width = 3840
config.pixel_height = 2160
config.frame_width = 16
config.frame_height = 9
ManimSlideScene = Slide

class CycloidRollingCircle(ManimSlideScene,MovingCameraScene):
    
    def construct(self):
        primary_text = "#CCD4D0"
        

        Result_1_Title = (
                            Tex(r"Classical closure criterion:")
                            .set_color(BLUE_B)
                            
                        )

        result_condition = Tex(
            r"For a non-degenerate hypotrochoid or epitrochoid, "
            r"the curve is closed if and only if"
        ).set_color(primary_text)

        result_equation = MathTex(
            r"\rho = \frac{R}{r} \in \mathbb{Q}"
        ).set_color(YELLOW)

        result_conclusion = Tex(
            r"If $\rho$ is irrational, the curve is not periodic "
            r"and therefore does not close."
        ).set_color(primary_text)

        result_content = VGroup(
            result_condition,
            result_equation,
            result_conclusion,
        ).arrange(DOWN, aligned_edge=ORIGIN, buff=0.3)

        result_content.scale_to_fit_width(14)
        result_box = SurroundingRectangle(
            result_content,
            color=BLUE_B,
            buff=0.4,
            corner_radius=0.15,
            stroke_width=2,
        )

        result_group = VGroup(result_box, result_content)
        result_group.next_to(Result_1_Title, DOWN, buff=0.45)

        self.next_slide()
        self.play(FadeIn(result_group, shift=DOWN * 0.3))