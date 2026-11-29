include <../common/common.scad>;

wall = 2;
rounding = wall / 4;

outerX = 64;
outerY = outerX * 2;
outerZ = 128;

innerX = outerX - wall;
innerY = outerY - (wall * 32);
innerZ = outerZ - wall;

difference() {
    cuboid([outerX, outerY, 5], except=[BOTTOM,TOP], rounding = rounding);
    union()  {
        translate([0, innerY / 2 + (wall / 4), wall * 2]) {
            cuboid([innerX, innerY, innerZ], except=[BOTTOM,TOP], rounding = rounding);
        }

        translate([0, -innerY / 2 - (wall / 4) , wall * 2]) {
            cuboid([innerX, innerY, innerZ], except=[BOTTOM,TOP], rounding = rounding);
        }
    }
}
