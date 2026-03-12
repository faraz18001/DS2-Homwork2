from manim import *

# ─────────────────────────────────────────────────────────
#  Configuration
# ─────────────────────────────────────────────────────────
TABLE_SIZE = 7
BOX_SIDE = 1.0
BOX_BUFF = 0.12
KEY_FONT = 30
LABEL_FONT = 22
INFO_FONT = 26
TITLE_FONT = 36
DIST_COLOR = RED
KEY_COLOR = BLUE
SWAP_COLOR = YELLOW
HOME_COLOR = GREEN


# ─────────────────────────────────────────────────────────
#  Scene 1 — Title Card
# ─────────────────────────────────────────────────────────
class TitleScene(Scene):
    def construct(self):
        title = Text("Robin Hood Hashing", font_size=56, color=BLUE, weight=BOLD)
        subtitle = Text(
            '"Steal from the rich, give to the poor"',
            font_size=28,
            color=YELLOW,
            slant=ITALIC,
        )
        subtitle.next_to(title, DOWN, buff=0.5)

        desc = VGroup(
            Text("A fairer variant of Linear Probing", font_size=24, color=GRAY),
            Text(
                "that balances probe distances across all keys.",
                font_size=24,
                color=GRAY,
            ),
        ).arrange(DOWN, buff=0.15)
        desc.next_to(subtitle, DOWN, buff=0.6)

        self.play(Write(title), run_time=1.5)
        self.play(FadeIn(subtitle, shift=UP * 0.3), run_time=1)
        self.play(FadeIn(desc, shift=UP * 0.3), run_time=1)
        self.wait(2)
        self.play(FadeOut(VGroup(title, subtitle, desc)))


# ─────────────────────────────────────────────────────────
#  Scene 2 — Standard Linear Probing (for comparison)
# ─────────────────────────────────────────────────────────
class LinearProbingScene(Scene):
    def construct(self):
        # --- Title ---
        title = Text("Standard Linear Probing", font_size=TITLE_FONT, color=WHITE)
        title.to_edge(UP, buff=0.4)
        self.play(Write(title))

        # --- Build the table ---
        boxes = VGroup(
            *[
                Square(side_length=BOX_SIDE, stroke_color=WHITE)
                for _ in range(TABLE_SIZE)
            ]
        )
        boxes.arrange(RIGHT, buff=BOX_BUFF).shift(UP * 0.3)

        indices = VGroup(
            *[
                Text(f"{i}", font_size=LABEL_FONT, color=GRAY).next_to(
                    boxes[i], UP, buff=0.2
                )
                for i in range(TABLE_SIZE)
            ]
        )

        self.play(Create(boxes), Write(indices))
        self.wait(0.5)

        # --- Helper: hash function label ---
        hash_label_area = boxes.get_bottom() + DOWN * 1.0

        # --- State tracking ---
        table_keys = [None] * TABLE_SIZE  # text mobjects
        table_dists = [None] * TABLE_SIZE  # distance labels

        def show_info(msg, color=YELLOW):
            info = Text(msg, font_size=INFO_FONT, color=color)
            info.move_to(hash_label_area)
            return info

        def insert_linear(key, home):
            """Insert with standard linear probing (no Robin Hood)."""
            info = show_info(f"Insert {key}:  h({key}) % {TABLE_SIZE} = {home}")
            self.play(Write(info))

            # Highlight home position
            self.play(
                boxes[home].animate.set_stroke(color=HOME_COLOR, width=4), run_time=0.4
            )

            idx = home
            probe_dist = 0
            while table_keys[idx] is not None:
                # Show collision
                cross = Cross(boxes[idx], stroke_color=RED, stroke_width=3).scale(0.4)
                self.play(FadeIn(cross), run_time=0.3)
                self.play(FadeOut(cross), run_time=0.2)
                idx = (idx + 1) % TABLE_SIZE
                probe_dist += 1

            # Place the key
            key_mob = Text(str(key), font_size=KEY_FONT, color=KEY_COLOR)
            key_mob.move_to(boxes[idx].get_center())
            dist_mob = Text(
                f"d={probe_dist}", font_size=LABEL_FONT - 2, color=DIST_COLOR
            )
            dist_mob.next_to(boxes[idx], DOWN, buff=0.2)

            self.play(FadeIn(key_mob, scale=1.3), run_time=0.5)
            self.play(Write(dist_mob), run_time=0.4)

            table_keys[idx] = key_mob
            table_dists[idx] = dist_mob

            # Reset box color
            self.play(
                boxes[home].animate.set_stroke(color=WHITE, width=2), run_time=0.3
            )
            self.play(FadeOut(info), run_time=0.3)
            self.wait(0.3)

        # --- Insertions ---
        # Keys chosen so collisions happen and probe distances become unequal
        insert_linear(14, 0)  # h=0, lands at 0, d=0
        insert_linear(7, 0)  # h=0, collision, lands at 1, d=1
        insert_linear(21, 0)  # h=0, collision ×2, lands at 2, d=2
        insert_linear(35, 0)  # h=0, collision ×3, lands at 3, d=3

        # --- Show unfairness ---
        unfair = Text(
            "Problem: later keys get pushed far from home!",
            font_size=24,
            color=RED,
        )
        unfair.move_to(hash_label_area + DOWN * 0.6)
        highlight_box = SurroundingRectangle(
            VGroup(table_dists[2], table_dists[3]),
            color=RED,
            buff=0.15,
        )
        self.play(Write(unfair), Create(highlight_box))
        self.wait(3)
        self.play(FadeOut(unfair), FadeOut(highlight_box))
        self.wait(1)


# ─────────────────────────────────────────────────────────
#  Scene 3 — Parking Analogy
# ─────────────────────────────────────────────────────────
class ParkingAnalogy(Scene):
    def construct(self):
        title = Text("The Parking Analogy", font_size=TITLE_FONT, color=WHITE)
        title.to_edge(UP, buff=0.4)
        self.play(Write(title))
        self.wait(0.3)

        # --- Draw parking spots ---
        spots = VGroup(
            *[Rectangle(width=1.1, height=1.6, stroke_color=GRAY_B) for _ in range(6)]
        ).arrange(RIGHT, buff=0.08)
        spots.shift(UP * 0.2)

        spot_labels = VGroup(
            *[
                Text(f"P{i}", font_size=18, color=GRAY).next_to(spots[i], UP, buff=0.15)
                for i in range(6)
            ]
        )
        self.play(Create(spots), Write(spot_labels))

        # --- Car emoji-like labels ---
        def make_car(label, color):
            car_body = RoundedRectangle(
                width=0.8,
                height=0.55,
                corner_radius=0.1,
                fill_color=color,
                fill_opacity=0.85,
                stroke_color=WHITE,
                stroke_width=1,
            )
            car_text = Text(label, font_size=16, color=WHITE)
            car_text.move_to(car_body.get_center())
            return VGroup(car_body, car_text)

        info_area = spots.get_bottom() + DOWN * 1.2

        # Car A prefers P1, parks at P1 (d=0)
        info1 = Text(
            "Car A prefers P1 → parks at P1 (distance = 0)", font_size=22, color=GREEN
        )
        info1.move_to(info_area)
        car_a = make_car("A", BLUE)
        car_a.move_to(spots[1].get_center())
        self.play(Write(info1))
        self.play(FadeIn(car_a, shift=DOWN * 0.3))
        self.wait(1)
        self.play(FadeOut(info1))

        # Car B prefers P1, parks at P2 (d=1)
        info2 = Text(
            "Car B prefers P1 → P1 taken → parks at P2 (distance = 1)",
            font_size=22,
            color=GREEN,
        )
        info2.move_to(info_area)
        car_b = make_car("B", TEAL)
        car_b.move_to(spots[2].get_center())
        self.play(Write(info2))
        self.play(FadeIn(car_b, shift=DOWN * 0.3))
        self.wait(1)
        self.play(FadeOut(info2))

        # Car C prefers P1 → probes → reaches Car A (d=0). Car C has d=1.
        info3 = Text(
            "Car C prefers P1 → drove 1 spot, but Car A is only 0 away…",
            font_size=22,
            color=YELLOW,
        )
        info3.move_to(info_area)
        self.play(Write(info3))
        self.wait(1.5)
        self.play(FadeOut(info3))

        # Robin Hood moment
        robin = Text(
            "Robin Hood: \"I've traveled farther — I'm taking your spot!\"",
            font_size=24,
            color=YELLOW,
            slant=ITALIC,
        )
        robin.move_to(info_area)
        self.play(Write(robin))

        # Swap animation: Car C takes P1, Car A gets displaced
        car_c = make_car("C", ORANGE)
        car_c.move_to(spots[1].get_center() + UP * 1.5)
        self.play(FadeIn(car_c, shift=DOWN * 0.3))

        # Swap
        self.play(
            car_a.animate.move_to(spots[2].get_center() + UP * 1.5),
            car_c.animate.move_to(spots[1].get_center()),
            run_time=1,
        )
        # Car A now re-parks: compare with Car B at P2 (d=1), Car A now has d=1 too → no swap, probe to P3
        self.play(car_a.animate.move_to(spots[3].get_center()), run_time=0.8)
        self.play(FadeOut(robin))

        result_text = Text(
            "Result: everyone is at most 2 spots from home — fair!",
            font_size=24,
            color=GREEN,
        )
        result_text.move_to(info_area)
        self.play(Write(result_text))
        self.wait(3)
        self.play(*[FadeOut(m) for m in self.mobjects])


# ─────────────────────────────────────────────────────────
#  Scene 4 — Full Robin Hood Hashing Demo (Main Scene)
# ─────────────────────────────────────────────────────────
class RobinHoodHashing(Scene):
    def construct(self):
        # ── Title ──
        title = Text("Robin Hood Hashing Demo", font_size=TITLE_FONT, color=WHITE)
        title.to_edge(UP, buff=0.35)
        hash_fn = Text("h(k) = k % 7", font_size=22, color=GRAY)
        hash_fn.next_to(title, DOWN, buff=0.2)
        self.play(Write(title), FadeIn(hash_fn))

        # ── Build table ──
        boxes = VGroup(
            *[
                Square(side_length=BOX_SIDE, stroke_color=WHITE)
                for _ in range(TABLE_SIZE)
            ]
        )
        boxes.arrange(RIGHT, buff=BOX_BUFF).next_to(hash_fn, DOWN, buff=0.6)

        indices = VGroup(
            *[
                Text(f"{i}", font_size=LABEL_FONT, color=GRAY).next_to(
                    boxes[i], UP, buff=0.15
                )
                for i in range(TABLE_SIZE)
            ]
        )
        self.play(Create(boxes), Write(indices))

        # ── Info area ──
        info_area = boxes.get_bottom() + DOWN * 0.9
        compare_area = info_area + DOWN * 0.55

        # ── State ──
        table = [None] * TABLE_SIZE  # (key_value, key_mob, dist_mob, dist_value)

        def get_dist_label(idx, d):
            t = Text(f"d={d}", font_size=LABEL_FONT - 2, color=DIST_COLOR)
            t.next_to(boxes[idx], DOWN, buff=0.15)
            return t

        def insert_robin_hood(key):
            home = key % TABLE_SIZE
            # --- Step 1: show hash computation ---
            info = Text(
                f"Insert {key}:  h({key}) = {key} % {TABLE_SIZE} = {home}",
                font_size=INFO_FONT,
                color=YELLOW,
            )
            info.move_to(info_area)
            self.play(Write(info))
            self.play(
                boxes[home].animate.set_stroke(color=HOME_COLOR, width=4), run_time=0.4
            )

            current_key = key
            current_dist = 0
            idx = home
            displaced_mob = None  # mobject of the key we're carrying

            while True:
                if table[idx] is None:
                    # --- Empty slot: place key ---
                    if displaced_mob is not None:
                        # We're carrying a displaced key — animate it moving here
                        self.play(
                            displaced_mob.animate.move_to(boxes[idx].get_center()),
                            run_time=0.5,
                        )
                        key_mob = displaced_mob
                    else:
                        key_mob = Text(
                            str(current_key), font_size=KEY_FONT, color=KEY_COLOR
                        )
                        key_mob.move_to(boxes[idx].get_center())
                        self.play(FadeIn(key_mob, scale=1.3), run_time=0.5)

                    dist_mob = get_dist_label(idx, current_dist)
                    self.play(Write(dist_mob), run_time=0.3)
                    table[idx] = (current_key, key_mob, dist_mob, current_dist)
                    break

                else:
                    existing_key, existing_mob, existing_dist_mob, existing_dist = (
                        table[idx]
                    )

                    if current_dist > existing_dist:
                        # --- Robin Hood swap! ---
                        swap_info = Text(
                            f"d({current_key})={current_dist} > d({existing_key})={existing_dist} → SWAP!",
                            font_size=INFO_FONT - 2,
                            color=SWAP_COLOR,
                        )
                        swap_info.move_to(compare_area)
                        self.play(Write(swap_info))

                        # Flash the box
                        self.play(
                            boxes[idx].animate.set_stroke(color=SWAP_COLOR, width=5),
                            run_time=0.3,
                        )

                        # Create mob for the incoming key if we don't have one yet
                        if displaced_mob is None:
                            new_key_mob = Text(
                                str(current_key), font_size=KEY_FONT, color=KEY_COLOR
                            )
                            new_key_mob.move_to(boxes[idx].get_center() + UP * 1.0)
                            self.play(
                                FadeIn(new_key_mob, shift=DOWN * 0.3), run_time=0.4
                            )
                        else:
                            new_key_mob = displaced_mob
                            self.play(
                                new_key_mob.animate.move_to(
                                    boxes[idx].get_center() + UP * 1.0
                                ),
                                run_time=0.4,
                            )

                        # Swap: new goes down, existing goes up
                        old_pos = existing_mob.get_center()
                        self.play(
                            new_key_mob.animate.move_to(old_pos),
                            existing_mob.animate.move_to(old_pos + UP * 1.0),
                            run_time=0.7,
                        )

                        # Update distance label
                        new_dist_mob = get_dist_label(idx, current_dist)
                        self.play(
                            FadeOut(existing_dist_mob),
                            FadeIn(new_dist_mob),
                            run_time=0.3,
                        )

                        # Update table
                        table[idx] = (
                            current_key,
                            new_key_mob,
                            new_dist_mob,
                            current_dist,
                        )

                        # The displaced key continues
                        displaced_mob = existing_mob
                        current_key = existing_key
                        current_dist = existing_dist

                        self.play(
                            boxes[idx].animate.set_stroke(color=WHITE, width=2),
                            FadeOut(swap_info),
                            run_time=0.3,
                        )

                    else:
                        # --- No swap — show comparison and move on ---
                        no_swap = Text(
                            f"d({current_key})={current_dist} ≤ d({existing_key})={existing_dist} → keep probing",
                            font_size=INFO_FONT - 4,
                            color=GRAY_B,
                        )
                        no_swap.move_to(compare_area)
                        self.play(Write(no_swap), run_time=0.5)
                        self.wait(0.5)
                        self.play(FadeOut(no_swap), run_time=0.3)

                    idx = (idx + 1) % TABLE_SIZE
                    current_dist += 1

            # Clean up
            self.play(
                boxes[home].animate.set_stroke(color=WHITE, width=2),
                FadeOut(info),
                run_time=0.4,
            )
            self.wait(0.5)

        # ── Run insertions ──
        # Carefully chosen keys that collide and trigger Robin Hood swaps
        insert_robin_hood(14)  # h=0, slot 0 empty → d=0
        insert_robin_hood(
            7
        )  # h=0, slot 0 occupied (14,d=0). 7's d=1>0 → no (0 ≤ 0) → probe to 1 → d=1
        insert_robin_hood(
            21
        )  # h=0, collides with 14(d=0)→ d1>0 SWAP! then displaced 14 d=1 vs 7(d=1) → no swap → probe to 2
        insert_robin_hood(35)  # h=0, more swaps
        insert_robin_hood(1)  # h=1, interesting interaction
        insert_robin_hood(8)  # h=1, more collisions

        # ── Final state ──
        final = Text("Final Table State", font_size=28, color=GREEN)
        final.move_to(info_area)
        self.play(Write(final))

        # Show max probe distance
        max_d = max(t[3] for t in table if t is not None)
        max_info = Text(
            f"Max probe distance = {max_d}  (variance is low!)",
            font_size=22,
            color=GREEN,
        )
        max_info.move_to(compare_area)
        self.play(FadeIn(max_info))
        self.wait(4)


# ─────────────────────────────────────────────────────────
#  Scene 5 — Key Takeaways
# ─────────────────────────────────────────────────────────
class KeyTakeaways(Scene):
    def construct(self):
        title = Text("Key Takeaways", font_size=TITLE_FONT, color=BLUE, weight=BOLD)
        title.to_edge(UP, buff=0.5)
        self.play(Write(title))

        points = VGroup(
            Text("1. Standard linear probing: first-come, first-served", font_size=24),
            Text("   → some keys end up very far from home", font_size=22, color=GRAY),
            Text("2. Robin Hood hashing adds a fairness rule:", font_size=24),
            Text(
                "   → if new key's probe distance > existing key's → SWAP",
                font_size=22,
                color=YELLOW,
            ),
            Text(
                "3. Displaced (richer) keys resume probing from the swap point",
                font_size=24,
            ),
            Text(
                "4. Result: probe distances become more uniform",
                font_size=24,
                color=GREEN,
            ),
            Text(
                "   → lower variance → more predictable lookups",
                font_size=22,
                color=GREEN,
            ),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        points.next_to(title, DOWN, buff=0.6)
        points.shift(LEFT * 1)

        for p in points:
            self.play(FadeIn(p, shift=RIGHT * 0.3), run_time=0.6)
            self.wait(0.4)

        self.wait(3)
