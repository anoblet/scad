include <../common/common.scad>
use <fonts/GoogleSans.ttf>

label = "Storage";
fontSize = 12;
font = "Google Sans:style=Bold";
baseThickness = 2;
textHeight = 1;
cornerRadius = 4;
part = "all"; // "all", "base", or "text" for separate material exports.

module rounded_sign(
    label = "Storage",
    font_size = 12,
    font = "Google Sans:style=Bold",
    base_thickness = 2,
    text_height = 1,
    corner_radius = 4,
    part = "all"
) {
    padding = 10;
    cut_epsilon = 0.01;

    assert(is_string(label) && len(label) > 0, "label must contain visible text");
    assert(len(search("\n", label)) == 0 && len(search("\r", label)) == 0, "label must be a single line");
    assert(font_size > 0, "font_size must be positive");
    assert(base_thickness > 0 && text_height > 0, "thickness and text height must be positive");
    assert(text_height < base_thickness, "text_height must be less than base_thickness for a solid backing");
    assert(part == "all" || part == "base" || part == "text", "part must be all, base, or text");
    assert(corner_radius > 0 && corner_radius <= padding, "corner_radius must be in (0, 10] mm");

    metrics = textmetrics(label, size = font_size, font = font);
    assert(!is_undef(metrics), "Enable textmetrics in an OpenSCAD build that supports it");
    assert(metrics.size[0] > 0 && metrics.size[1] > 0, "label must contain visible text");

    sign_size = metrics.size + [2 * padding, 2 * padding];
    text_origin = -metrics.position - metrics.size / 2;

    module lettering(extra_height = 0) {
        translate([text_origin[0], text_origin[1], base_thickness - text_height]) {
            linear_extrude(height = text_height + extra_height) {
                text(label, size = font_size, font = font);
            }
        }
    }

    if (part == "all" || part == "base") {
        color("black") {
            difference() {
                linear_extrude(height = base_thickness) {
                    offset(r = corner_radius) {
                        square(sign_size - [2 * corner_radius, 2 * corner_radius], center = true);
                    }
                }
                lettering(cut_epsilon);
            }
        }
    }

    if (part == "all" || part == "text") {
        color("white") lettering();
    }
}

module main() {
    // Place the text face on the build plate for every material export.
    translate([0, 0, baseThickness])
    rotate([180, 0, 0])
    rounded_sign(
        label = label,
        font_size = fontSize,
        font = font,
        base_thickness = baseThickness,
        text_height = textHeight,
        corner_radius = cornerRadius,
        part = part
    );
}

main();
