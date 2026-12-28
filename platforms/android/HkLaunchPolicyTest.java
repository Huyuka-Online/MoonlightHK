// SPDX-License-Identifier: GPL-3.0-only
package com.limelight.nvstream.http;

public final class HkLaunchPolicyTest {
    static int count;
    private static void check(boolean ok) { if (!ok) throw new AssertionError("check "+count); count++; }
    public static void main(String[] args) {
        check("f8700dee-832f-4b38-bb3f-f0c1ba6c0944".equals(HkLaunchPolicy.canonicalUuid("F8700DEE-832F-4B38-BB3F-F0C1BA6C0944")));
        check(HkLaunchPolicy.canonicalUuid(null) == null);
        check(HkLaunchPolicy.canonicalUuid("1-2-3-4-5") == null);
        check(HkLaunchPolicy.canonicalUuid("00000000-0000-0000-0000-000000000000") == null);
        check(HkLaunchPolicy.canonicalUuid("f8700dee-832f-4b38-bb3f-f0c1ba6c0944&mode=malformed") == null);
        check("59.940".equals(HkLaunchPolicy.hostRate("launch", false, 60, 59940)));
        check("119.880".equals(HkLaunchPolicy.hostRate("launch", false, 120, 119880)));
        check("239.760".equals(HkLaunchPolicy.hostRate("launch", false, 240, 239760)));
        check("60".equals(HkLaunchPolicy.hostRate("resume", false, 60, 59940)));
        check("60".equals(HkLaunchPolicy.hostRate("launch", true, 60, 59940)));
        check("120".equals(HkLaunchPolicy.hostRate("launch", false, 120, 59940)));
        check("60".equals(HkLaunchPolicy.hostRate("launch", false, 60, 0)));
        System.out.println("HK launch policy: " + count + " checks passed");
    }
}
