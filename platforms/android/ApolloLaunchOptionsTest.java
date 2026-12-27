/* SPDX-License-Identifier: GPL-3.0-only */
package com.limelight.nvstream.http;

public final class ApolloLaunchOptionsTest {
    public static void main(String[] args) {
        int cases = 0;
        for (String verb : new String[] {"launch", "resume", "cancel", null}) {
            for (boolean enabled : new boolean[] {false, true}) {
                for (boolean nvidia : new boolean[] {false, true}) {
                    boolean expected = "launch".equals(verb) && enabled && !nvidia;
                    if (ApolloLaunchOptions.requestVirtualDisplay(verb, enabled, nvidia) != expected) {
                        throw new AssertionError("Incorrect launch options: " + verb + ", " + enabled + ", " + nvidia);
                    }
                    cases++;
                }
            }
        }
        System.out.println("Apollo virtual display policy passed " + cases + " cases.");
    }
}
