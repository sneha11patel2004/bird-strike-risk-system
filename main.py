from detection.detect import get_positions
from behaviour.movement import (
    get_behaviour_sequence,
    get_density,
    get_runway_zone,
)
from prediction.model import (
    predict_risk,
    explain_risk,
    risk_score,
    confidence_score,
)


def main():
    # The demo uses two consecutive sample images from the data/ folder.
    frame1 = get_positions("data/frame1.jpg")
    frame2 = get_positions("data/frame2.jpg")

    bird_count = len(frame2)
    behaviour = get_behaviour_sequence([frame1, frame2])
    density = get_density(frame2)

    # Keep the runway-zone image height consistent with the video API.
    zone = get_runway_zone(frame2, image_height=800)

    risk = predict_risk(bird_count, behaviour, density, zone)
    score = risk_score(bird_count, density, zone)
    confidence = confidence_score(score)
    explanation = explain_risk(density, zone, behaviour)

    print("\n===== BIRD STRIKE RISK REPORT =====")
    print(f"Bird count: {bird_count}")
    print(f"Behaviour: {behaviour}")
    print(f"Flock density: {density}")
    print(f"Runway zone: {zone}")
    print(f"Predicted risk: {risk}")
    print(f"Risk score: {score}")
    print(f"Heuristic confidence: {confidence:.0%}")
    print(f"Explanation: {explanation}")


if __name__ == "__main__":
    main()
