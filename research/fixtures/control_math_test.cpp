#include "control_math.h"
#include <cmath>
#include <iostream>
#include <limits>
#include <stdexcept>

using namespace StudioControl;
int checks=0;
void check(bool ok,const char* label) {
    ++checks;
    if(!ok) throw std::runtime_error(label);
}
void near(double a,double b,const char* label,double eps=1e-9) {
    check(std::abs(a-b)<=eps,label);
}

int main() {
    // Equal physical stick magnitude yields equal speed regardless of angle.
    for(double radius: {0.,.1,.19,.190001,.25,.5,.75,1.}) {
        const auto straight=Radial({radius,0.});
        const auto diagonal=Radial({radius/std::sqrt(2.),radius/std::sqrt(2.)});
        near(Length(straight),Length(diagonal),"radial directional consistency");
        near(Length(straight),std::clamp((radius-DeadZone)/(1.-DeadZone),0.,1.),"radial magnitude");
        near(diagonal.Forward,diagonal.Side,"radial angle");
    }
    near(Length(Radial({1.,1.})),1.,"full diagonal cap");
    near(Length(Radial({.09,.12})),0.,"neutral stick drift");
    near(Length(Radial({std::numeric_limits<double>::quiet_NaN(),0.})),0.,"nonfinite stick rejection");
    near(Length(Resolve(true,false,false,false,{1.,1.})),1.,"keyboard vs controller arbitration");
    near(Resolve(true,false,false,false,{0.,1.}).Side,0.,"no controller drift during keyboard");
    near(Length(Resolve(true,true,false,false,{1.,1.})),0.,"opposed keys stop");
    near(Length(Resolve(true,false,true,false,{})),1.,"diagonal keyboard capped");
    near(Resolve(true,false,true,false,{}).Forward,1./std::sqrt(2.),"diagonal component");
    near(Resolve(false,false,false,false,{0.,.5}).Side,(.5-DeadZone)/(1.-DeadZone),"analog precision");
    near(Speed(true,true),100.,"walk overrides run");
    near(Speed(false,false),220.,"default pace");
    near(Speed(false,true),460.,"run pace");
    near(Length(Displacement({1.,0.},-1.,false,true)),0.,"negative delta rejected");
    near(Length(Displacement({1.,0.},std::numeric_limits<double>::infinity(),false,true)),0.,"infinite delta rejected");
    for(int fps: {24,30,60,120,144,240}) {
        for(bool walk: {false,true}) for(bool run: {false,true}) {
            for(Axes input: {Resolve(true,false,false,false,{}),Resolve(true,false,true,false,{}),Radial({.45,.35})}) {
                Axes total{};
                for(int tick=0;tick<fps*5;++tick) {
                    auto step=Displacement(input,1./fps,walk,run);
                    total.Forward+=step.Forward; total.Side+=step.Side;
                }
                near(Length(total),Length(input)*Speed(walk,run)*5.,"five second movement invariance",1e-7);
            }
        }
    }
    for(int i=-100;i<=100;++i) for(int j=-100;j<=100;++j) {
        const auto v=Radial({i/100.,j/100.});
        check(std::isfinite(v.Forward)&&std::isfinite(v.Side)&&Length(v)<=1.+1e-12,"radial domain sweep");
    }
    std::cout<<"PASS: "<<checks<<" control checks; frames 24/30/60/120/144/240 Hz\n";
}
