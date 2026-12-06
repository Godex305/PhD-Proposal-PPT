from manim import *  # type: ignore[reportMissingImports]
from manim import config  # type: ignore[reportMissingImports]
from manim.mobject.logo import ManimBanner  # type: ignore[reportMissingImports]
from manim_slides import Slide  # type: ignore[reportMissingImports]
import numpy as np  # type: ignore[reportMissingImports]
config.pixel_width = 3840
config.pixel_height = 2160
config.frame_width = 16
config.frame_height = 9

ManimSlideScene = Slide


class Phd_Proposal(MovingCameraScene,ManimSlideScene):

    def construct(self):
        self.wait_time_between_slides = 0.1
        primary_text = "#CCD4D0"
        accent_text = BLUE_B

        def make_bullet_stack(items, heading, max_height=5.8):
            bullets = VGroup(
                *[BulletedList(item).set_color(accent_text) for item in items]
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
            scale_factor = min(14.4 / bullets.width, max_height / bullets.height)
            bullets.scale(scale_factor)
            bullets.next_to(heading, DOWN, buff=0.55).to_edge(LEFT, buff=0.8)
            return bullets

        Manim_Logo = ManimBanner(dark_theme=True).scale(1.5)
        Phd_Proposal_Text = (
            Tex(r"PhD Research Proposal")
            .scale(1)
            .to_edge(UP)
            .shift(DOWN)
            .set_color(primary_text)
        )
        self.next_slide(loop=True)
        self.play(Create(Manim_Logo), run_time=4)
        self.wait(2)
        self.play(FadeOut(Manim_Logo))
        self.next_slide()
        self.play(FadeIn(Phd_Proposal_Text, shift=DOWN * 0.4), run_time=1)
        self.next_slide()

        Title_Text_1 = Tex(
            r"$\mathbb{M}$athematical $\mathbb{A}$nalysis of "
            r"$\mathbb{H}$ypotrochoid and"
        )
        Title_Text_2 = Tex(r"$\mathbb{E}$pitrochoid $\mathbb{C}$urves")

        Title_Group = (
            VGroup(Title_Text_1, Title_Text_2)
            .arrange(DOWN, buff=0.2)
            .set_color_by_gradient(YELLOW, BLUE_D)
            .scale(1.3)
            .shift(UP * 0.5)
        )
        Title_Text_3 = (
            Tex(
                r"$\mathbb{G}$eometry - $\mathbb{P}$arametrization - "
                r"$\mathbb{P}$eriodicity"
            )
            .scale(0.8)
            .next_to(Title_Group, DOWN, buff=0.4)
            .set_color(BLUE_B)
            .shift(DOWN * 0.2)
        )

        self.play(Write(Title_Group), run_time=3.5)
        self.play(FadeIn(Title_Text_3, shift=DOWN * 0.5))

        self.next_slide()
        Author = Tex(r"Jay Jhala").set_color("#F8FAFC")
        Qualification = Tex(r"M.Sc. Mathematics -- CSIR NET").set_color("#CBD5E1")
        University = Tex(
            r"Department of Mathematics, University of Delhi"
        ).set_color("#94A3B8")
        Proposed_research_area = Tex(
            r"Proposed Research Area: Euclidean Geometry \& Celestial Mechanics"
        ).set_color("#CBD5E1")

        candidate_details = (
            VGroup(Author, Qualification, Proposed_research_area, University)
            .arrange(DOWN, buff=0.18)
            .scale(0.5)
            .to_edge(DOWN, buff=0.75)
        )

        rectangle_1 = SurroundingRectangle(
            candidate_details, color=BLUE_B, buff=0.4, corner_radius=0.2
        )
        self.next_slide()
        self.play(FadeIn(candidate_details), Create(rectangle_1))
        self.next_slide()
        Contents_text = (
            Tex(r"Contents")
            .scale(1.25)
            .to_corner(UL, buff=0.65)
            .set_color(primary_text)
        )
        Wipe_1 = VGroup(
            Phd_Proposal_Text, Title_Group, Title_Text_3, candidate_details, rectangle_1
        )
        self.wipe(Wipe_1, Contents_text, direction=LEFT)
        self.next_slide()

        Section_1_Intro = Tex(r"1. Introduction").scale(0.8).set_color(primary_text)
        Topics_of_Section_1 = (
            BulletedList("Abstract", "Current state of knowledge")
            .scale(0.55)
            .set_color(accent_text)
        )
        Section_1_Row = VGroup(Section_1_Intro, Topics_of_Section_1).arrange(
            DOWN, aligned_edge=LEFT, buff=0.4
        ).shift(LEFT*1.5)

        Section_2_Spirographs = (
            Tex(r"2. Spirograph Curves").scale(0.8).set_color(primary_text)
        )
        Topics_of_Section_2 = (
            BulletedList(
                "Origin and terminology of the Spirograph",
                "Parametric equations of Spirographs",
                "Established results",
            )
            .scale(0.55)
            .set_color(accent_text)
        )
        Section_2_Row = VGroup(Section_2_Spirographs, Topics_of_Section_2).arrange(
            DOWN, aligned_edge=LEFT, buff=0.4
        ).shift(LEFT*1.5)

        Section_3_Proposal = (
            Tex(r"3. Proposed time-bounded extension")
            .scale(0.8)
            .set_color(primary_text)
        )

        Section_4_References = (
            Tex(r"4. References").scale(0.8).set_color(primary_text)
        )

        contents_rows = VGroup(
            Section_1_Row,
            Section_2_Row,
            Section_3_Proposal,
            Section_4_References,
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        contents_scale = min(14.4 / contents_rows.width, 6.7 / contents_rows.height)
        contents_rows.scale(contents_scale)
        contents_rows.next_to(Contents_text, DOWN, aligned_edge=LEFT, buff=0.45)
        contents_rows.to_edge(LEFT, buff=0.85)

        self.play(FadeIn(Section_1_Row, shift=RIGHT * 0.2))
        self.next_slide()
        self.play(FadeIn(Section_2_Row, shift=RIGHT * 0.2))
        self.next_slide()
        self.play(FadeIn(Section_3_Proposal, shift=RIGHT * 0.2))
        self.next_slide()
        self.play(FadeIn(Section_4_References, shift=RIGHT * 0.2))

        self.next_slide()

        Abstract = (
            Tex(r"Abstract")
            .scale(1.25)
            .to_corner(UL, buff=0.65)
            .set_color(primary_text)
        )

        self.wipe(VGroup(Contents_text, contents_rows), Abstract, direction=LEFT)
        self.next_slide()

        abstract_bullets = make_bullet_stack(
            [
                "Symmetric patterns often possess considerable aesthetic appeal, "
                "although they can be difficult to draw accurately by hand.",
                "The Spirograph is a popular drawing toy that produces intricate "
                "symmetric patterns.",
                "While experimenting with these patterns in Python, I became "
                "interested in their parametric equations and in questions about "
                "periodicity, loops, and numbers of revolutions.",
            ],
            Abstract,
        )
        Abstract_Point_1, Abstract_Point_2, Abstract_Point_3 = abstract_bullets

        self.play(FadeIn(Abstract_Point_1,shift=DOWN*0.5))

        self.next_slide()

        self.play(FadeIn(Abstract_Point_2,shift=DOWN*0.5))

        Point_1_and_2 = VGroup(Abstract_Point_1,Abstract_Point_2,Abstract)
        self.next_slide()
        def gear_polygon(
            center,
            root_radius,
            tip_radius,
            teeth,
            color,
            fill_color=None,
            fill_opacity=0.0,
            stroke_width=2.0,
        ):
            """Create a simple radial gear with two vertices per tooth."""
            points = []
            center = np.array(center, dtype=float)
            for i in range(teeth):
                base_angle = TAU * i / teeth
                for angle, radius in (
                    (base_angle, root_radius),
                    (base_angle + 0.22 * TAU / teeth, tip_radius),
                    (base_angle + 0.78 * TAU / teeth, tip_radius),
                    (base_angle + TAU / teeth, root_radius),
                ):
                    points.append(center + radius * np.array([np.cos(angle), np.sin(angle), 0]))

            gear = VMobject()
            gear.set_points_as_corners(points + [points[0]])
            gear.set_stroke(color=color, width=stroke_width)
            gear.set_fill(fill_color or color, opacity=fill_opacity)
            return gear



        R = 3.55
        r = 1.32
        d = 1.02
        teeth = 48
        pen_count = 5
        revolutions = 2
        final_angle = revolutions * TAU

        ring = gear_polygon(
            ORIGIN,
            root_radius=R - 0.20,
            tip_radius=R + 0.04,
            teeth=teeth,
            color=BLUE_C,
            fill_color="#06263A",
            fill_opacity=0.92,
            stroke_width=2.2,
        )
        inner_boundary = gear_polygon(
            ORIGIN,
            root_radius=R - 0.56,
            tip_radius=R - 0.32,
            teeth=teeth,
            color=BLUE_C,
            stroke_width=1.4,
        )
        inner_cutout = Circle(
            radius=R - 0.56,
            color=BLACK,
            stroke_width=0,
            fill_color=BLACK,
            fill_opacity=1,
        )

        theta = ValueTracker(0.0)
        gear_center = lambda: (R - r) * np.array(
            [np.cos(theta.get_value()), np.sin(theta.get_value()), 0]
        )
        gear_rotation = lambda: -(R - r) / r * theta.get_value()

        rolling_gear = always_redraw(
            lambda: gear_polygon(
                gear_center(),
                root_radius=r - 0.13,
                tip_radius=r + 0.10,
                teeth=round(teeth * r / R),
                color=PINK,
                fill_color="#6D2868",
                fill_opacity=0.88,
                stroke_width=2.0,
            ).rotate(gear_rotation(), about_point=gear_center())
        )
        axle = always_redraw(
            lambda: Dot(gear_center(), radius=0.12, color=ORANGE)
        )

        pen_colors = [TEAL_A, YELLOW_A, GREEN_B, PURPLE_B, BLUE]
        pen_angles = np.linspace(0, TAU, pen_count, endpoint=False)

        def pen_position(local_angle):
            local = d * np.array(
                [np.cos(local_angle), np.sin(local_angle), 0]
            )
            c = gear_center()
            a = gear_rotation()
            return c + np.array(
                [
                    local[0] * np.cos(a) - local[1] * np.sin(a),
                    local[0] * np.sin(a) + local[1] * np.cos(a),
                    0,
                ]
            )

        traces = []
        pens = []
        arms = []
        for local_angle, color in zip(pen_angles, pen_colors):
            trace = always_redraw(
                lambda local_angle=local_angle, color=color: ParametricFunction(
                    lambda u: (R - r)
                    * np.array([np.cos(u), np.sin(u), 0])
                    + d
                    * np.array(
                        [
                            np.cos(local_angle - (R - r) / r * u),
                            np.sin(local_angle - (R - r) / r * u),
                            0,
                        ]
                    ),
                    t_range=(0, max(theta.get_value(), 1e-6)),
                    color=color,
                    stroke_width=2.0,
                )
            )
            arm = always_redraw(
                lambda local_angle=local_angle, color=color: Line(
                    gear_center(), pen_position(local_angle), color=color, stroke_width=2
                )
            )
            pen = always_redraw(
                lambda local_angle=local_angle, color=color: Dot(
                    pen_position(local_angle), radius=0.075, color=color
                )
            )
            traces.append(trace)
            arms.append(arm)
            pens.append(pen)

            Gear_Group = VGroup(ring,
            inner_cutout,
            inner_boundary,
            rolling_gear,
            axle)

        self.wait(1)
        self.wipe(Point_1_and_2,Gear_Group,direction=UP)
        self.next_slide(loop=True)
        self.play(
            *[Create(trace) for trace in traces],
            *[Create(arm) for arm in arms],
            *[FadeIn(pen) for pen in pens],
            run_time=1,
        )
        self.play(
            theta.animate.set_value(final_angle),
            run_time=10,
            rate_func=linear,
        )
        trace_group = VGroup(*traces, *arms, *pens)
        whole_gear_group = VGroup(trace_group, Gear_Group)
        self.next_slide()
        self.wipe(whole_gear_group,Point_1_and_2,direction=DOWN)
        self.next_slide()
        self.play(FadeIn(Abstract_Point_3,shift=DOWN*0.5))
        self.next_slide()

        Slide_3_Group = VGroup(Abstract_Point_3,Abstract_Point_1,Abstract_Point_2,Abstract)
        Current_State_of_Knowledge = (
            Tex(r"Current State of Knowledge")
            .scale(1.25)
            .to_corner(UL, buff=0.65)
            .set_color(primary_text)
        )
        
        self.wipe(Slide_3_Group,Current_State_of_Knowledge,direction=LEFT)
        self.next_slide()
        knowledge_bullets = make_bullet_stack(
            [
                "Several studies have explored the mathematics of Spirograph "
                "patterns. William E. Cavanaugh (1975) investigated the "
                "relationship between the number of cusps and the greatest "
                "common divisor of the numbers of teeth on the gears.",
                "Karin M. Deck (1999) presented parametric equations for the "
                "coordinates of Spirograph curves.",
                "Despite this body of work, there is room for a unified, "
                "accessible analysis of the parametric equations, approximations "
                "of open Spirographs, and the location of the tracing point.",
            ],
            Current_State_of_Knowledge,
        )
        C_S_K_Point_1, C_S_K_Point_2, C_S_K_Point_3 = knowledge_bullets
        
        self.play(FadeIn(C_S_K_Point_1,shift=DOWN*0.5))
        
        self.next_slide()

        self.play(FadeIn(C_S_K_Point_2,shift=DOWN*0.5))

        self.next_slide()

        self.play(FadeIn(C_S_K_Point_3,shift=DOWN*0.5))

        self.next_slide()

        Section_3_Group = VGroup(C_S_K_Point_1,C_S_K_Point_2,C_S_K_Point_3,Current_State_of_Knowledge)

        Spirograph_Curves_Section_1 = (
            Tex(r"Spirograph Curves")
            .scale(1.25)
            .to_corner(UL, buff=0.65)
            .set_color(primary_text)
        )

        self.wipe(Section_3_Group,Spirograph_Curves_Section_1,direction=LEFT)

        self.next_slide()

        Spirograph_sub_sec_1 = (
            Tex(r"Origin and Terminology of the Spirograph")
            .scale(1.15)
            .to_corner(UL, buff=0.65)
            .set_color(primary_text)
        )

        self.play(Transform(Spirograph_Curves_Section_1,Spirograph_sub_sec_1))

        self.next_slide()

        Spirograph_Text = Tex(r"$\mathbb{S}$pirographs").set_color(primary_text).scale(3).set_color_by_gradient(YELLOW,BLUE)

        self.play(FadeIn(Spirograph_Text,shift=DOWN))
        self.next_slide()

        Cycloid_text = Tex(r"$\mathbb{C}$ycloid").set_color_by_gradient(YELLOW,BLUE).scale(3)

        self.play(Transform(Spirograph_Text,Cycloid_text))
        self.next_slide()

        Hypocycloid_Text = Tex(r"$\mathbb{H}$ypocycloids").set_color_by_gradient(YELLOW,BLUE).scale(3)

        self.play(Transform(Spirograph_Text,Hypocycloid_Text))
        self.next_slide()

        Epicycloid_Text = Tex(r"$\mathbb{E}$picycloid").set_color_by_gradient(YELLOW,BLUE).scale(3)

        self.play(Transform(Spirograph_Text,Epicycloid_Text))
        self.next_slide()
        Hypotrochoid_text = Tex(r"$\mathbb{H}$ypotrochoid").set_color_by_gradient(YELLOW,BLUE).scale(3)
        self.play(Transform(Spirograph_Text,Hypotrochoid_text))
        self.next_slide()

        Epitrochoid_text = Tex(r"$\mathbb{E}$pitrochoid").set_color_by_gradient(YELLOW,BLUE).scale(3)

        self.next_slide()
        self.play(Transform(Spirograph_Text,Epitrochoid_text))

        self.next_slide()

        self.play(FadeOut(Spirograph_Text,shift=UP))

        self.next_slide()

        Definition__Text = (
            Tex(r"Definition:")
            .set_color(BLUE_B)
            .next_to(Spirograph_Curves_Section_1, DOWN, aligned_edge=LEFT, buff=0.45)
            .align_to(Spirograph_Curves_Section_1, LEFT)
        )

        self.play(FadeIn(Definition__Text,shift=(DOWN)))

        self.next_slide()


        Cycloid_Def = Tex(r"""A \textit{cycloid} is the curve traced by a fixed point 
        on the circumference of a circle as the circle rolls, 
        without slipping, along a straight line.""",tex_environment="flushleft",font_size=40).set_color(primary_text)
        box = SurroundingRectangle(Cycloid_Def,buff=0.3,corner_radius= 0.2,color=BLUE)

        Cycloid_Def_Group = VGroup(Cycloid_Def,box).scale(1)

        self.play(FadeIn(Cycloid_Def_Group,shift = DOWN*0.4))

        self.next_slide()


        radius = 0.5
        rolling_length = 3 * PI
        baseline_y = -1.7
        start_x = -rolling_length / 2
        end_x = start_x + rolling_length

        

        baseline = Line(
            [start_x, baseline_y, 0],
            [end_x, baseline_y, 0],
            color=BLUE_C,
            stroke_width=6,
        )
        left_label = MathTex("0").scale(0.65).next_to(baseline.get_start(), DOWN)
        right_label = MathTex("3\\pi").scale(0.65).next_to(
            baseline.get_end(), DOWN
        )
        cycloid_baseline = VGroup(baseline, left_label, right_label)
        Wipe_2 = VGroup(Cycloid_Def_Group,Definition__Text,Spirograph_Curves_Section_1)
        self.wipe(Wipe_2,cycloid_baseline,direction=UP)
        self.next_slide()

        theta = ValueTracker(0)

        def center_position():
            return np.array(
                [
                    start_x + radius * theta.get_value(),
                    baseline_y + radius,
                    0,
                ]
            )

        def point_position():
            angle = theta.get_value()
            return center_position() + radius * np.array(
                [np.sin(angle), -np.cos(angle), 0]
            )

        circle = Circle(
            radius=radius,
            color=BLUE,
            stroke_width=5,
            fill_color=BLUE_E,
            fill_opacity=0.25,
        )
        circle.move_to(center_position())
        circle.add_updater(lambda mob: mob.move_to(center_position()))

        center = Dot(center_position(), radius=0.08, color=RED)
        center.add_updater(lambda mob: mob.move_to(center_position()))
        self.play(FadeIn(circle), FadeIn(center))
        self.next_slide()

        rolling_point = Dot(point_position(), radius=0.1, color=YELLOW_A)
        rolling_point.add_updater(lambda mob: mob.move_to(point_position()))
        radius_line = always_redraw(
            lambda: Line(
                center_position(),
                point_position(),
                color=YELLOW_A,
                stroke_width=3,
            )
        )
        self.play(FadeIn(rolling_point), Create(radius_line))
        self.next_slide()

        trace = TracedPath(
            rolling_point.get_center,
            stroke_color=GREEN_C,
            stroke_width=5,
        )
        trace.set_z_index(1)
        rolling_point.set_z_index(2)
        self.add(trace)
        self.next_slide()
        self.play(
                    theta.animate.set_value(6 * PI),
                    run_time=5,
                    rate_func=linear,
                )
        self.play(FadeOut(trace))
        self.next_slide()
        Cycloid_animation_group = VGroup(trace,rolling_point,cycloid_baseline,center,circle,radius_line)
        self.wipe(Cycloid_animation_group,Wipe_2,direction=DOWN)
        self.next_slide()

        Trochoid_Def  = Tex(r"""A \textit{trochoid} is the curve traced by a point at a fixed distance $d$ from
the centre of a circle of radius $r$ as the circle rolls, without slipping, along a straight line.""",tex_environment="flushleft",font_size=40).set_color(primary_text)

        box_2 = SurroundingRectangle(Trochoid_Def,buff=0.3,corner_radius= 0.2,color=BLUE)
        Trochoid_def_Group = VGroup(Trochoid_Def,box_2)

        self.play(Transform(Cycloid_Def_Group,Trochoid_def_Group))
        self.next_slide()
        Wipe_2 = VGroup(Cycloid_Def_Group,Definition__Text,Spirograph_Curves_Section_1)
        self.wipe(Wipe_2,cycloid_baseline,direction=UP)
        self.next_slide()
        theta = ValueTracker(0)
        point_distance = ValueTracker(0.28)

        def center_position():
            return np.array(
                [
                    start_x + radius * theta.get_value(),
                    baseline_y + radius,
                    0,
                ]
            )

        def point_position():
            angle = theta.get_value()
            return center_position() + point_distance.get_value() * np.array(
                [np.sin(angle), -np.cos(angle), 0]
            )

        circle = Circle(
            radius=radius,
            color=YELLOW,
            stroke_width=5,
            fill_color=BLUE_E,
            fill_opacity=0.25,
        )
        circle.move_to(center_position())
        circle.add_updater(lambda mob: mob.move_to(center_position()))

        center = Dot(center_position(), radius=0.08, color=RED)
        center.add_updater(lambda mob: mob.move_to(center_position()))
        self.play(FadeIn(circle), FadeIn(center))
        self.next_slide()

        rolling_point = Dot(point_position(), radius=0.1, color=YELLOW_A)
        rolling_point.add_updater(lambda mob: mob.move_to(point_position()))
        radius_line = always_redraw(
            lambda: Line(
                center_position(),
                point_position(),
                color=YELLOW_A,
                stroke_width=3,
            )
        )
        self.play(FadeIn(rolling_point), Create(radius_line))
        self.next_slide()

        inside_trace = TracedPath(
            rolling_point.get_center,
            stroke_color=GREEN_B,
            stroke_width=5,
        )
        inside_label = Tex(r"Point inside the circle").scale(0.75).to_corner(UR, buff=0.65).set_color(primary_text)
        self.add(inside_trace)
        inside_trace.set_z_index(1)
        rolling_point.set_z_index(2)
        self.play(FadeIn(inside_label))
        self.next_slide()

        self.play(
            theta.animate.set_value(6 * PI),
            run_time=6,
            rate_func=linear,
        )
        self.next_slide()

        self.play(FadeOut(inside_trace), FadeOut(inside_label))
        self.play(
            theta.animate.set_value(0),
            run_time=4,
            rate_func=linear,
        )
        self.next_slide()

        outside_distance = 0.9
        outside_label = Tex(r"Point outside the circle").scale(0.75).to_corner(UR, buff=0.65).set_color(primary_text)
        self.play(
            point_distance.animate.set_value(outside_distance),
            FadeIn(outside_label),
            run_time=2,
        )
        self.next_slide()

        outside_trace = TracedPath(
            rolling_point.get_center,
            stroke_color=ORANGE,
            stroke_width=5,
        )
        self.add(outside_trace)
        outside_trace.set_z_index(1)
        rolling_point.set_z_index(2)
        self.wait(0.5)
        self.next_slide()

        self.play(
            theta.animate.set_value(6 * PI),
            run_time=6,
            rate_func=linear,
        )
        self.play(FadeOut(outside_trace))
        self.next_slide()
        Trochoid_Wipe_Group = VGroup(
            outside_label, center, rolling_point, radius_line, circle, cycloid_baseline
        )
        self.wipe(Trochoid_Wipe_Group,Wipe_2,direction=DOWN)

        Curtate_Prolate_Def = BulletedList(
            r"If $0<d<r$, the tracing point lies inside the rolling circle, "
            r"and the resulting curve is called a \textit{curtate trochoid}.",
            r"If $d>r$, the tracing point lies outside the rolling circle, "
            r"and the resulting curve is called a \textit{prolate trochoid}.",
            height=4.6,
            width=13,
        ).set_color(primary_text).move_to(DOWN * 0.65)

        box_3 = SurroundingRectangle(
            Curtate_Prolate_Def,
            buff=0.3,
            corner_radius=0.2,
            color=BLUE,
        )
        Curtate_Prolate_Def_Group = VGroup(Curtate_Prolate_Def, box_3)
        self.next_slide()
        self.play(Transform(Cycloid_Def_Group,Curtate_Prolate_Def_Group))

        self.next_slide()

        Spirograph_Curves_Section_1_Group = VGroup(Spirograph_Curves_Section_1,Definition__Text,Cycloid_Def_Group)

        #self.wipe(Spirograph_Curves_Section_1_Group,Spirograph_Curves_Section_2,direction=LEFT)

        self.next_slide()

        Definition_Spirograph = Tex(
            r"""A \textit{Spirograph} curve is traced by a point fixed relative to a circle
            that rolls, without slipping, along the inside or outside of another fixed circle.\\
            \quad\textbullet\ Internal rolling produces a \textit{hypotrochoid}; external rolling
            produces an \textit{epitrochoid}.\\
            \quad\textbullet\ If the tracing point lies on the rolling circle, these special cases
            are a \textit{hypocycloid} and an \textit{epicycloid}, respectively.""",
            tex_environment="flushleft",
            font_size=40,
        ).set_color(primary_text)

        box_3 = SurroundingRectangle(Definition_Spirograph,buff=0.3,corner_radius= 0.2,color=BLUE_B)

        Spirograph_Def_Group=VGroup(Definition_Spirograph,box_3).shift(DOWN*0.5)

        self.play(
            Transform(Cycloid_Def_Group,Spirograph_Def_Group)
        )
        Wipe_3 = VGroup(Cycloid_Def_Group,Spirograph_Curves_Section_1,Definition__Text)

        self.next_slide()

        fixed_radius = 1.25
        rolling_radius = 0.48
        left_fixed_center = LEFT * 3.35 + DOWN * 0.15
        right_fixed_center = RIGHT * 3.35 + DOWN * 0.15
        phase_duration = 5

        

        left_guide = Line(
            left_fixed_center + LEFT * fixed_radius,
            left_fixed_center + RIGHT * fixed_radius,
            color=BLUE_C,
            stroke_width=7,
        )
        right_guide = Line(
            right_fixed_center + LEFT * fixed_radius,
            right_fixed_center + RIGHT * fixed_radius,
            color=BLUE_C,
            stroke_width=5,
        )
        line_Group = VGroup(left_guide,right_guide)
        self.wipe(Wipe_3,line_Group,direction=UP)
        self.next_slide()

        left_fixed = Circle(
            radius=fixed_radius,
            color=BLUE_C,
            stroke_width=4,
            fill_color=BLUE_E,
            fill_opacity=0.15,
        ).move_to(left_fixed_center)
        right_fixed = Circle(
            radius=fixed_radius,
            color=BLUE_C,
            stroke_width=4,
            fill_color=BLUE_E,
            fill_opacity=0.15,
        ).move_to(right_fixed_center)
        self.play(Transform(left_guide, left_fixed), Transform(right_guide, right_fixed))
        left_fixed = left_guide
        right_fixed = right_guide
        self.next_slide()

        left_label = Tex("Internal rolling").scale(0.7).next_to(
            left_fixed, DOWN, buff=0.18
        ).shift(DOWN*1.2).set_color(primary_text)
        right_label = Tex("External rolling").scale(0.7).next_to(
            right_fixed, DOWN, buff=0.18
        ).shift(DOWN*1.2).set_color(primary_text)
        self.play(FadeIn(left_label), FadeIn(right_label))

        theta = ValueTracker(0)
        point_distance = ValueTracker(0.28)

        def left_center():
            angle = theta.get_value()
            return left_fixed_center + (fixed_radius - rolling_radius) * np.array(
                [np.cos(angle), np.sin(angle), 0]
            )

        def right_center():
            angle = theta.get_value()
            return right_fixed_center + (fixed_radius + rolling_radius) * np.array(
                [np.cos(angle), np.sin(angle), 0]
            )

        def left_point():
            angle = theta.get_value()
            rolling_angle = -(fixed_radius - rolling_radius) / rolling_radius * angle
            return left_center() + point_distance.get_value() * np.array(
                [np.cos(rolling_angle), np.sin(rolling_angle), 0]
            )

        def right_point():
            angle = theta.get_value()
            rolling_angle = (fixed_radius + rolling_radius) / rolling_radius * angle
            return right_center() + point_distance.get_value() * np.array(
                [np.cos(rolling_angle), np.sin(rolling_angle), 0]
            )

        left_rolling = Circle(
            radius=rolling_radius,
            color=YELLOW,
            stroke_width=4,
            fill_color=TEAL_E,
            fill_opacity=0.55,
        ).move_to(left_center())
        right_rolling = Circle(
            radius=rolling_radius,
            color=YELLOW,
            stroke_width=4,
            fill_color=PURPLE_E,
            fill_opacity=0.55,
        ).move_to(right_center())
        left_rolling.add_updater(lambda mob: mob.move_to(left_center()))
        right_rolling.add_updater(lambda mob: mob.move_to(right_center()))

        left_center_dot = Dot(left_center(), radius=0.06, color=RED)
        right_center_dot = Dot(right_center(), radius=0.06, color=RED)
        left_center_dot.add_updater(lambda mob: mob.move_to(left_center()))
        right_center_dot.add_updater(lambda mob: mob.move_to(right_center()))

        left_point_dot = Dot(left_point(), radius=0.08, color=GREEN_B)
        right_point_dot = Dot(right_point(), radius=0.08, color=ORANGE)
        left_point_dot.add_updater(lambda mob: mob.move_to(left_point()))
        right_point_dot.add_updater(lambda mob: mob.move_to(right_point()))

        radii = VGroup(
            always_redraw(
                lambda: Line(left_center(), left_point(), color=GREEN_B, stroke_width=3)
            ),
            always_redraw(
                lambda: Line(
                    right_center(), right_point(), color=ORANGE, stroke_width=3
                )
            ),
        )
        self.play(
            Create(left_rolling),
            Create(right_rolling),
            FadeIn(left_center_dot),
            FadeIn(right_center_dot),
            FadeIn(left_point_dot),
            FadeIn(right_point_dot),
            Create(radii),
        )
        self.next_slide()

        def trace_phase(distance, label_text, left_color, right_color):
            point_distance.set_value(distance)
            phase_label = Tex(label_text).scale(0.55).to_edge(UP, buff=0.6)
            left_trace = TracedPath(
                left_point_dot.get_center,
                stroke_color=left_color,
                stroke_width=4,
            )
            right_trace = TracedPath(
                right_point_dot.get_center,
                stroke_color=right_color,
                stroke_width=4,
            )
            self.add(left_trace, right_trace)
            self.play(FadeIn(phase_label))
            self.next_slide()
            self.play(
                theta.animate.set_value(theta.get_value() + 5*TAU),
                run_time=phase_duration,
                rate_func=linear,
            )
            self.next_slide()
            self.play(FadeOut(phase_label))
            self.remove(left_trace, right_trace)

        trace_phase(
            0.28,
            r"Point inside each rolling circle: hypotrochoid and epitrochoid",
            GREEN_B,
            ORANGE,
        )
        trace_phase(
            rolling_radius,
            r"Point on each rolling circle: hypocycloid and epicycloid",
            YELLOW_B,
            RED_B,
        )
        trace_phase(
            rolling_radius + 0.34,
            r"Point outside each rolling circle: hypotrochoid and epitrochoid",
            PINK,
            PURPLE_B,
        )
        self.wait(2)
        self.next_slide()
        Wipe_4 = VGroup(line_Group,left_rolling,right_rolling,left_label,right_label,left_center_dot,right_center_dot,left_point_dot,right_point_dot,radii)
        self.wipe(Wipe_4,Wipe_3,direction=DOWN)

        self.next_slide()

        Spirograph_sub_sec_2 = (
                    Tex(r"Parametric equations of Spirograph")
                    .scale(1.15)
                    .to_corner(UL, buff=0.65)
                    .set_color(primary_text)
                )
        self.wipe(Wipe_3,Spirograph_sub_sec_2)

        self.next_slide()

        axes = Axes(
                    x_range=[-4, 4, 1],
                    y_range=[-4, 4, 1],
            
                    x_length=8,
                    y_length=8,
            
                    
            
                    axis_config={
                    "color": ManimColor("#AEB8C4"),
                    "stroke_width": 2,
                    "stroke_opacity": 0.8,
                    "include_tip": True,
                    "include_ticks": True,
                    "tip_width": 0.18,
                    "tip_shape": StealthTip,
                    "tip_height": 0.18,
                },
            )
        self.wipe(Spirograph_sub_sec_2,axes,direction=UP)
        self.next_slide()
        fixed_circle = Circle(radius=3,
                            stroke_width=4,
                            color=BLUE,
                            )
        self.play(Create(fixed_circle))

        self.next_slide()
        fixed_circle_center = Dot(ORIGIN,color=BLUE)
        fixed_circle_label = Tex(r'$O$').set_color(primary_text).next_to(fixed_circle_center,DOWN)

        fixed_circle_center_group = VGroup(fixed_circle_center,fixed_circle_label)

        self.play(Create(fixed_circle_center_group))
        self.next_slide()
        self.play(FadeOut(fixed_circle_center_group))

        fixed_circle_radius = Line(fixed_circle_center.get_center(),fixed_circle.get_start())
        b1 = Brace(fixed_circle_radius).set_color(primary_text)
        b1_text=b1.get_text("$R$").set_color(primary_text)
        fixed_circle_radius_label_group = VGroup(b1,b1_text).scale(0.9)

        self.play(Write(fixed_circle_radius_label_group))
        self.next_slide()
        self.play(FadeOut(fixed_circle_radius_label_group))
        rotation_center = ORIGIN
        theta_tracker = ValueTracker(110)
        reference_line = fixed_circle_radius.copy()
        moving_line = reference_line.copy()
        reference_angle = reference_line.get_angle()

        moving_line.rotate(
            theta_tracker.get_value() * DEGREES, about_point=rotation_center
        )
        angle_arc = always_redraw(
            lambda: Arc(
                radius=0.55,
                start_angle=reference_angle,
                angle=theta_tracker.get_value() * DEGREES,
                arc_center=rotation_center,
                color=primary_text,
                stroke_width=4,
            )
        )
        angle_label = always_redraw(
            lambda: MathTex(r"\theta")
            .set_color(primary_text)
            .move_to(
                rotation_center
                + 0.9
                * np.array(
                    [
                        np.cos(
                            reference_angle
                            + theta_tracker.get_value() * DEGREES / 2
                        ),
                        np.sin(
                            reference_angle
                            + theta_tracker.get_value() * DEGREES / 2
                        ),
                        0,
                    ]
                )
                + 0.35
                * np.array(
                    [
                        -np.sin(
                            reference_angle
                            + theta_tracker.get_value() * DEGREES / 2
                        ),
                        np.cos(
                            reference_angle
                            + theta_tracker.get_value() * DEGREES / 2
                        ),
                        0,
                    ]
                )
            )
        )
        angle_Group = VGroup(reference_line, moving_line, angle_arc, angle_label)
        self.play(FadeIn(angle_Group))
        self.wait()

        moving_line.add_updater(
            lambda mob: mob.become(reference_line.copy()).rotate(
                theta_tracker.get_value() * DEGREES, about_point=rotation_center
            )
        )

        self.play(theta_tracker.animate.set_value(40), run_time=0.5)
        self.play(theta_tracker.animate.increment_value(140), run_time=0.5)
        self.play(theta_tracker.animate.set_value(350), run_time=0.5)

        self.next_slide()
        self.play(FadeOut(angle_Group))

        rotating_circle = Circle(
                                radius=1,
                                color=YELLOW,
                                stroke_width=4
                                ).move_to([2,0,0])
        self.play(Create(rotating_circle))

        self.next_slide()
        self.play(
        self.camera.frame.animate
        .move_to(rotating_circle.get_center())
        .scale(1/1.6),
        run_time=1.5,
)
        self.next_slide()
        rotating_circle_center=Dot(rotating_circle.get_center(),color=YELLOW)
        rotating_circle_label= Tex(r"$Q$").next_to(rotating_circle_center,DOWN).set_color(primary_text)
        rotating_circle_center_group=VGroup(rotating_circle_center,rotating_circle_label).scale(0.7).shift(UP*0.1)

        self.play(Create(rotating_circle_center_group))
        self.next_slide()

        self.play(FadeOut(rotating_circle_center_group))
        rotating_circle_radius = Line(rotating_circle_center.get_center(),rotating_circle.get_start())
        b2 = Brace(rotating_circle_radius).set_color(primary_text)
        b2_text=b2.get_text("$r$").set_color(primary_text)
        rotating_circle_radius_label_group = VGroup(b2,b2_text).scale(0.7).shift(UP*0.2)

        self.play(Write(rotating_circle_radius_label_group))

        self.next_slide()

        self.play(FadeOut(rotating_circle_radius_label_group))
        length_tracker = ValueTracker(0.15)

        center = rotating_circle.get_center()
        direction = rotating_circle.get_start() - center
        direction /= np.linalg.norm(direction)
        max_length = 1.6

        pen_arm = always_redraw(
            lambda: Line(
                center,
                center + direction * length_tracker.get_value(),
                color=GREEN,
                stroke_width=4,
            )
        )
        pen_tip = always_redraw(
            lambda: Dot(pen_arm.get_end(), color=RED, radius=0.07)
        )
        d_label = always_redraw(
            lambda: MathTex(r"d")
            .set_color(primary_text)
            .scale(0.7)
            .move_to(
                center
                + direction * (length_tracker.get_value() / 2)
                + rotate_vector(direction, PI / 2) * 0.2
            )
        )

        pen_length_group = VGroup(pen_arm, pen_tip, d_label)
        self.play(Create(pen_length_group))

        self.next_slide()
        self.play(
            length_tracker.animate.set_value(max_length),
            run_time=2,
            rate_func=smooth,
        )
        self.play(
            length_tracker.animate.set_value(0.15),
            run_time=2,
            rate_func=smooth,
        )
        
        
        self.next_slide()

        self.play(
                self.camera.frame.animate
                .move_to(ORIGIN)
                .scale(1.6),
                run_time=1.5,
        )
        self.wait(1)
        fade_out_group = VGroup(fixed_circle,rotating_circle,pen_length_group,axes)

        self.wipe(fade_out_group,Spirograph_sub_sec_2,direction=DOWN)

        self.next_slide()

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

        self.next_slide()
        self.play(FadeOut(current_group, shift=UP), run_time=0.8)
        

                
        self.next_slide()
        Spirograph_sub_sec_3 = (
                    Tex(r"Established results")
                    .scale(1.15)
                    .to_corner(UL, buff=0.65)
                    .set_color(primary_text)
                )
        self.wipe(Spirograph_sub_sec_2,Spirograph_sub_sec_3)
        self.next_slide()


        Result_1_Title = (
                    Tex(r"Classical closure criterion (1842):")
                    .set_color(BLUE_B)
                    .next_to(Spirograph_sub_sec_3, DOWN, aligned_edge=LEFT, buff=0.45)
                    .align_to(Spirograph_sub_sec_3, LEFT)
                )
        self.play(FadeIn(Result_1_Title,shift=DOWN*0.5))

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

        result_group = VGroup(result_box, result_content).move_to(ORIGIN)

        self.next_slide()
        self.play(FadeIn(result_group, shift=DOWN * 0.3))
        Wipe_6 = VGroup(result_group,Result_1_Title)
        Result_2_Title = (
            Tex(r"Dirichlet's approximation theorem")
                            .set_color(BLUE_B)
                            .next_to(Spirograph_sub_sec_3, DOWN, aligned_edge=LEFT, buff=0.45)
                            .align_to(Spirograph_sub_sec_3, LEFT)
                        )
        self.next_slide()
        self.wipe(Wipe_6,Result_2_Title)
        self.next_slide()
        result_condition_2 = Tex(
                            r"For every irrational number $\rho$, there "
                            r"exist infinitely many integers $p$ and $q>0$ such that"
                        ).set_color(primary_text)
                
        result_equation_2 = MathTex(
            r"\left|\rho-\dfrac{p}{q}\right|<\dfrac{1}{q^2}."
        ).set_color(YELLOW)

        

        result_content_2 = VGroup(
            result_condition_2,
            result_equation_2,
        ).arrange(DOWN, aligned_edge=ORIGIN, buff=0.3)

        result_content_2.scale_to_fit_width(14)
        result_box_2 = SurroundingRectangle(
            result_content,
            color=BLUE_B,
            buff=0.4,
            corner_radius=0.15,
            stroke_width=2,
        )
        
        self.next_slide()
        result_group_2 = VGroup(result_box_2, result_content_2).move_to(ORIGIN)
        Wipe_7 = VGroup(result_group_2,Result_2_Title)
        self.play(FadeIn(result_group_2, shift=DOWN * 0.3))

        Consequence_Text = Tex(r"Therefore, an irrational-ratio Spirograph can be approximated by closed rational-ratio curves. ",tex_environment="flushleft").set_color(primary_text).scale(0.8)
        self.next_slide()
        self.wipe(result_group_2,Consequence_Text)

        Wipe_8=VGroup(Spirograph_sub_sec_3,Result_2_Title,Consequence_Text)

        self.next_slide()

        Section_4 = (
                            Tex(r"Proposed time-bounded extension")
                            .scale(1.15)
                            .to_corner(UL, buff=0.65)
                            .set_color(primary_text)
                        )
        self.wipe(Wipe_8,Section_4)

        intro = Tex(
            r"""Approximation over the entire infinite trajectory is too strong for many
            practical purposes. The proposed work will instead examine convergence over
            a prescribed observation interval.""",
            tex_environment="flushleft",
            font_size=30,
        ).set_color(accent_text)

        time_interval = MathTex(r"0 \leq t \leq T,\qquad T>0").set_color(primary_text)

        notation = Tex(
            r"""where $T$ is the time bound. If the angular speed is $\omega$, then $\theta=\omega t$.""",
            tex_environment="flushleft",
            font_size=30,
        ).set_color(accent_text)

        curve_definitions = Tex(
            r"""Let $\gamma_{\rho}(t)$ denote the Spirograph generated by the possibly
            irrational ratio $\rho$, and let $\gamma_{p/q}(t)$ denote the closed curve
            generated by the rational ratio $p/q$. Define the finite-time approximation
            error by""",
            tex_environment="flushleft",
            font_size=30,
        ).set_color(accent_text)

        error_formula = MathTex(
            r"E_T\left(\rho,\frac{p}{q}\right)"
            r"="
            r"\sup_{0\leq t\leq T}"
            r"\left\|\gamma_{\rho}(t)-\gamma_{p/q}(t)\right\|."
        ).set_color(YELLOW)

        content = VGroup(
            intro,
            time_interval,
            notation,
            curve_definitions,
            error_formula,
        ).arrange(DOWN, buff=0.3)

        content.scale(min(16 / content.width, 6 / content.height))
        content.move_to(ORIGIN)

        self.play(FadeIn(content, shift=DOWN))
        self.next_slide()

        Section_4_sub_sec_1 = Tex(r"Proposed objectives").next_to(Section_4,DOWN*1.2).align_to(Section_4,LEFT).shift(RIGHT*0.5).set_color(primary_text).scale(0.9)

        self.wipe(content,Section_4_sub_sec_1)
        self.next_slide()
        objectives = BulletedList(
            r"derive sharp, Spirograph-specific error bounds in terms of $T,r,d,\omega,$ and $|\rho-p/q|$; ",
            r"determine the optimal rational approximation under simultaneous accuracy and closure-time constraints;",
            r"compare the time-bounded optimum with the classical continued-fraction convergents; ",
            height=4.6,
            width=13,
        ).set_color(BLUE_B).shift(UP)

        self.play(FadeIn(objectives),shift=DOWN)

        self.next_slide()

        conclusion_line = BulletedList(
            r"Thus, the original contribution sought by this project is a quantitative, time-bounded selection problem: among the established rational approximations to an irrational ratio, determine which closed Spirograph best represents the irrational-ratio trajectory within a prescribed period of observation.",height=4.6,width=13,
        ).set_color(BLUE_B).next_to(objectives,DOWN)

        self.play(FadeIn(conclusion_line),shift=DOWN)

        Wipe_9 = VGroup(Section_4,Section_4_sub_sec_1,objectives,conclusion_line)
        self.next_slide()
        Section_5 = (
                            Tex(r"References")
                            .scale(1.15)
                            .to_corner(UL, buff=0.65)
                            .set_color(primary_text)
                        ).to_corner(UL)


        self.wipe(Wipe_9,Section_5,direction=LEFT)
        self.next_slide()

        references = VGroup(
            Tex(
                r"[1] Cavanaugh, W. E. (1975). The Spirograph and the greatest common factor. "
                r"\textit{The Mathematics Teacher}, 68(2), 162--163.",
                tex_environment="flushleft",
                font_size=26,
            ),
            Tex(
                r"[2] Deck, K. M. (1999). Spirograph Math. "
                r"\textit{Humanistic Mathematics Network Journal}, 19.",
                tex_environment="flushleft",
                font_size=26,
            ),
            Tex(
                r"[3] Konkar, R. (2022). Flattening the curve of Spirographs. "
                r"\textit{Recreational Mathematics Magazine}, 9(16).",
                tex_environment="flushleft",
                font_size=26,
            ),
            Tex(
                r"[4] National Museum of American History. Toy, Spirograph. "
                r"Smithsonian Institution.",
                tex_environment="flushleft",
                font_size=26,
            ),
            Tex(
                r"[5] O'Connor, J. J., and Robertson, E. F. Cycloid. "
                r"\textit{MacTutor History of Mathematics Archive}, "
                r"University of St Andrews.",
                tex_environment="flushleft",
                font_size=26,
            ),
            Tex(
                r"[6] Hardy, G. H., and Wright, E. M. (2008). "
                r"\textit{An Introduction to the Theory of Numbers} (6th ed.). "
                r"Oxford University Press.",
                tex_environment="flushleft",
                font_size=26,
            ),
            Tex(
                r"[7] Khinchin, A. Ya. (1997). \textit{Continued Fractions}. "
                r"Dover Publications.",
                tex_environment="flushleft",
                font_size=26,
            ),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        references.set_color(BLUE_B)
        references.next_to(Section_5, DOWN, aligned_edge=LEFT, buff=0.45)
        references.to_edge(LEFT, buff=0.1).shift(RIGHT*2+DOWN*0.5)

        fit_scale = min(1.3, 14.5 / references.width, 6.6 / references.height)
        references.scale(fit_scale)

        self.play(FadeIn(references, shift=DOWN))

        self.next_slide()

        Wipe_10 = VGroup(references,Section_5)

        Thank_you = Tex(r"$\mathbb{T}$hank $\mathbb{Y}$ou").set_color_by_gradient(YELLOW,BLUE).scale(5)

        self.play(ReplacementTransform(Wipe_10,Thank_you))

        NUM_POINTS = 30000
        START_T = 0
        END_T = 15 * PI
        RUN_TIME = 25

        i = np.arange(NUM_POINTS, dtype=np.float32)
        x = i % 200
        y = i // 200

        k = (x / 8.0) - 12.5
        e = (y / 8.0) - 12.0
        o = 2.0 - np.sqrt(k * k + e * e) / 3.0
        d = -5.0 * np.abs(np.sin(k / 2.0) * np.cos(0.6 * e))

        t = ValueTracker(START_T)
        cloud_opacity = ValueTracker(0.0)
        art = PMobject()

        def update_art(mob):
            theta = t.get_value()

            qx = x + e * np.cos(theta) + d * k * np.sin(d + theta)
            qy = y - 9.0 * d * o + (y * e) / 19.0 + d * e * np.cos(d + theta)

            X = 0.7 * qx + k * o
            Y = 0.7 * qy + e * o

            mx = (X - 80.0) * 0.05
            my = (Y - 90.0) * 0.05 + 2
            mask = (mx > -150) & (mx < 150) & (my > -100) & (my < 100)

            px = mx[mask]
            py = my[mask]
            points = np.zeros((len(px), 3), dtype=np.float32)
            points[:, 0] = px
            points[:, 1] = py
            mob.set_points(points)

            factor = np.clip((py + 3.0) / 6.0, 0.0, 1.0)
            lower_color = np.array(YELLOW_D.to_rgb())
            upper_color = np.array(BLUE_D.to_rgb())
            rgb = (
                lower_color[None, :] * (1.0 - factor[:, None])
                + upper_color[None, :] * factor[:, None]
            )
            mob.rgbas = np.column_stack(
                (
                    rgb,
                    np.full(
                        len(px),
                        cloud_opacity.get_value(),
                        dtype=np.float32,
                    ),
                )
            )

        update_art(art)
        art.add_updater(update_art)

        self.next_slide()
        self.play(FadeOut(Thank_you))
        self.wait()
        self.camera.frame.scale(1.6)
        self.add(art)
        self.next_slide(loop=True)
        self.play(t.animate.set_value(END_T),
                    run_time=RUN_TIME,
                    rate_func=linear,)
