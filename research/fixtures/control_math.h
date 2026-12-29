#pragma once

#include <algorithm>
#include <cmath>

// Independent of Unreal and its frame loop so the very same math can be
// exercised by a lightweight native test without launching an editor.
namespace StudioControl
{
    struct Axes { double Forward=0.; double Side=0.; };
    inline constexpr double DeadZone=.19;
    inline constexpr double WalkSpeed=100.;
    inline constexpr double JogSpeed=220.;
    inline constexpr double RunSpeed=460.;

    inline double Axis(double Value)
    {
        return std::isfinite(Value) ? std::clamp(Value,-1.,1.) : 0.;
    }

    inline double Length(Axes V) { return std::hypot(V.Forward,V.Side); }

    inline Axes UnitCap(Axes V)
    {
        V={Axis(V.Forward),Axis(V.Side)};
        const double M=Length(V);
        return M>1. ? Axes{V.Forward/M,V.Side/M} : V;
    }

    // Scale both axes together: a circular dead zone keeps the angle and
    // partial stick magnitude consistent across cardinal and diagonal input.
    inline Axes Radial(Axes Raw)
    {
        Raw={Axis(Raw.Forward),Axis(Raw.Side)};
        const double M=Length(Raw);
        if (M<=DeadZone) return {};
        const double Gain=std::clamp((M-DeadZone)/(1.-DeadZone),0.,1.)/M;
        return {Raw.Forward*Gain,Raw.Side*Gain};
    }

    // Bindings are logical directions, not additive sources. Keyboard intent
    // wins whenever a movement key is held, including opposed directions.
    // That prevents stale/drifting analog input from steering keyboard play.
    inline Axes Resolve(bool Forward,bool Back,bool Right,bool Left,Axes RawStick)
    {
        if (Forward||Back||Right||Left)
            return UnitCap({double(Forward)-double(Back),double(Right)-double(Left)});
        return Radial(RawStick);
    }

    inline double Speed(bool Walk,bool Run)
    {
        return Walk?WalkSpeed:Run?RunSpeed:JogSpeed;
    }

    inline Axes Displacement(Axes Input,double Seconds,bool Walk,bool Run)
    {
        if (!std::isfinite(Seconds)||Seconds<=0.) return {};
        const double Gain=Seconds*Speed(Walk,Run);
        // Resolve already caps the magnitude. A second cap protects future callers.
        const Axes Safe=UnitCap(Input);
        return {Safe.Forward*Gain,Safe.Side*Gain};
    }
}
