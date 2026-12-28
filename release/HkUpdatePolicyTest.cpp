// SPDX-License-Identifier: GPL-3.0-only
#include "hkupdatepolicy.h"
#include <cassert>
#include <iostream>
using namespace HkUpdatePolicy;
int main() {
    auto v = parseVersion("0.5.7"), old = parseVersion("0.5.6"), stable = parseVersion("0.5.8"), test = parseVersion("0.5.9");
    assert(v.valid && !parseVersion("0.05.7").valid && !parseVersion("0.5.7.1").valid &&
           !parseVersion("0.5.-1").valid && !parseVersion("0.5.").valid);
    assert(!eligible(Stable, v, 4, old, 0));
    assert(!eligible(Stable, old, 0, v, 4));
    assert(eligible(UntilStable, old, 0, v, 4));
    assert(eligible(Stable, v, 4, stable, 0));
    assert(!eligible(ContinuousTest, v, 4, stable, 0));
    assert(eligible(ContinuousTest, v, 4, test, 5));
    assert(!eligible(ContinuousTest, v, 4, test, 4));
    assert(!eligible(UntilStable, v, 4, v, 0));
    assert(prefer(UntilStable, 4, stable, 0, test, 5));
    assert(!prefer(UntilStable, 4, test, 5, stable, 0));
    assert(prefer(UntilStable, 0, test, 5, stable, 0));
    bool participated = false;
    assert(normalizedChannel(-1, 0, participated) == Stable && !participated);
    assert(normalizedChannel(UntilStable, 0, participated) == UntilStable && !participated);
    assert(normalizedChannel(UntilStable, 4, participated) == UntilStable && participated);
    assert(normalizedChannel(UntilStable, 0, participated) == Stable && !participated);
    assert(normalizedChannel(ContinuousTest, 4, participated) == ContinuousTest && !participated);
    assert(normalizedChannel(ContinuousTest, 0, participated) == ContinuousTest);
    std::cout << "Update channel policy tests passed\n";
}
