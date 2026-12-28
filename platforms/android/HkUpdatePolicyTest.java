// SPDX-License-Identifier: GPL-3.0-only
package com.limelight;

public final class HkUpdatePolicyTest {
    private static void require(boolean ok) { if(!ok)throw new AssertionError(); }
    public static void main(String[] args) {
        int[] old=HkUpdatePolicy.parseVersion("0.5.6"), current=HkUpdatePolicy.parseVersion("0.5.7"),
              stable=HkUpdatePolicy.parseVersion("0.5.8"), next=HkUpdatePolicy.parseVersion("0.5.9");
        require(current!=null && HkUpdatePolicy.parseVersion("0.05.7")==null && HkUpdatePolicy.parseVersion("0.5.7.1")==null && HkUpdatePolicy.parseVersion("0.5.-1")==null);
        require(!HkUpdatePolicy.eligible(0,current,4,old,0));
        require(!HkUpdatePolicy.eligible(0,old,0,current,4));
        require(HkUpdatePolicy.eligible(1,old,0,current,4));
        require(HkUpdatePolicy.eligible(0,current,4,stable,0));
        require(!HkUpdatePolicy.eligible(2,current,4,stable,0));
        require(HkUpdatePolicy.eligible(2,current,4,next,5));
        require(!HkUpdatePolicy.eligible(2,current,4,next,4));
        require(!HkUpdatePolicy.eligible(1,current,4,current,0));
        require(HkUpdatePolicy.prefer(1,4,stable,0,next,5));
        require(!HkUpdatePolicy.prefer(1,4,next,5,stable,0));
        require(HkUpdatePolicy.prefer(1,0,next,5,stable,0));
        require(HkUpdatePolicy.normalize(-1,0,false)==0);
        require(HkUpdatePolicy.normalize(1,0,false)==1);
        require(HkUpdatePolicy.normalize(1,4,false)==1 && HkUpdatePolicy.participated(1,4));
        require(HkUpdatePolicy.normalize(1,0,true)==0 && !HkUpdatePolicy.participated(0,0));
        require(HkUpdatePolicy.normalize(2,0,true)==2 && !HkUpdatePolicy.participated(2,4));
        System.out.println("Android update channel policy tests passed");
    }
}
