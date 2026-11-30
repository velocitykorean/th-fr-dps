"""Channel curriculum + thin wrapper around the shared story engine."""

import json
import os

import config
from metadata_engine import build_metadata
from story_engine import generate_story

FREUD_CURRICULUM = [
    {
        "id": "ep_1",
        "topic": "The Architecture of the Unconscious: Id, Ego, and Superego",
        "focus": "A deep psychoanalytic examination of Freud's structural model of the mind: the primal drives of the Id, the conscious mediator of the Ego, and the ruthless moral tyranny of the Superego.",
        "thumbnail_title_1": "THE UNCONSCIOUS ID",
        "thumbnail_title_2": "EGO & GUILT",
        "thumbnail_hook": "The Secret War Inside Your Mind",
        "acts": [
            ("Act 1: The Iceberg of Consciousness", "The revelation that conscious awareness is merely the visible tip of an immense, submerged mental realm."),
            ("Act 2: The Id: The Boiling Cauldron of Desire", "Primal instincts, the pleasure principle, and the uncivilized biological drives that govern human action."),
            ("Act 3: The Ego: The Beleaguered Mediator", "Balancing the brutal demands of the Id against the harsh constraints of reality and survival."),
            ("Act 4: The Superego: The Internalized Tyrant", "The birth of guilt, the harsh judgment of the internalized father, and the psychological roots of neurosis."),
            ("Act 5: Psychoanalytic Awakening: Reclaiming the Unconscious", "Freud's famous dictum: 'Where Id was, there Ego shall be.' How self-knowledge liberates the human spirit.")
        ]
    },
    {
        "id": "ep_2",
        "topic": "The Interpretation of Dreams: The Royal Road to the Unconscious",
        "focus": "Unlocking Freud's magnum opus: how dreams serve as the masked fulfillments of repressed desires through condensation, displacement, and censorship.",
        "thumbnail_title_1": "SECRET OF DREAMS",
        "thumbnail_title_2": "UNCONSCIOUS DESIRE",
        "thumbnail_hook": "What Your Nightmares Really Mean",
        "acts": [
            ("Act 1: The Royal Road: Why We Dream", "The nocturnal theater of the soul and the collapse of daytime censorship."),
            ("Act 2: Manifest vs. Latent Content", "The dream as remembered versus the subterranean forbidden thoughts driving it."),
            ("Act 3: The Machinery of Dream-Work", "Condensation, displacement, and the symbolic language of the unconscious mind."),
            ("Act 4: Nightmares and the Compulsion to Repeat", "When dreams become crucibles of trauma and unresolved anxiety."),
            ("Act 5: The Interpreted Self: Deciphering the Riddle of Night", "How confronting dream-language reveals the hidden truth of our deepest emotional longing.")
        ]
    },
    {
        "id": "ep_3",
        "topic": "Defense Mechanisms: The Hidden Masks of the Human Ego",
        "focus": "How the ego shields itself from unbearable truths: repression, projection, rationalization, reaction formation, and sublimation.",
        "thumbnail_title_1": "DEFENSE MECHANISMS",
        "thumbnail_title_2": "WHY WE LIE",
        "thumbnail_hook": "How Your Mind Fools You",
        "acts": [
            ("Act 1: The Fortress of the Ego", "Why truth is often too painful to confront directly and the necessity of psychological armor."),
            ("Act 2: Repression and the Return of the Repressed", "Buried thoughts do not die; they are buried alive and fester into symptomatic suffering."),
            ("Act 3: Projection: Hating in Others What You Deny in Yourself", "The mirror of hostility and how we cast our darkest traits onto friends and enemies."),
            ("Act 4: Rationalization and Reaction Formation", "The sophisticated lies we tell ourselves to justify weakness, envy, and moral compromise."),
            ("Act 5: Sublimation: The Supreme Alchemy", "Channeling primitive libido and rage into monumental art, science, and civilization.")
        ]
    },
    {
        "id": "ep_4",
        "topic": "Civilization and Its Discontents: The High Price of Human Order",
        "focus": "Why human happiness is fundamentally incompatible with modern society: instinctual renunciation and universal guilt.",
        "thumbnail_title_1": "CIVILIZATION'S PRICE",
        "thumbnail_title_2": "MODERN NEUROSIS",
        "thumbnail_hook": "Why Society Makes Us Sick",
        "acts": [
            ("Act 1: The Tragic Bargain", "Renouncing primal freedom for safety and security."),
            ("Act 2: The Aggressive Instinct", "Homo homini lupus: man is a wolf to man."),
            ("Act 3: The Genesis of Modern Guilt", "How civilization turns aggression inward through the superego."),
            ("Act 4: The Neurotic Epidemic", "Why peace of order produces sickness of spirit."),
            ("Act 5: Beyond Discontent: The Courage of Conscious Existence", "Finding equilibrium between animal instinct and civilized restraint.")
        ]
    },
    {
        "id": "ep_5",
        "topic": "Beyond the Pleasure Principle: Eros and Thanatos (The Death Drive)",
        "focus": "The dark, subterranean instinct that competes with life: the human compulsion to repeat trauma and seek the stillness of nothingness.",
        "thumbnail_title_1": "EROS & THANATOS",
        "thumbnail_title_2": "THE DEATH DRIVE",
        "thumbnail_hook": "Why We Destroy What We Love",
        "acts": [
            ("Act 1: The Mystery of Repetition Compulsion", "Why do human beings return repeatedly to destructive relationships and pain?"),
            ("Act 2: The Pleasure Principle and Its Limits", "Recognizing that human behavior is not governed solely by the pursuit of pleasure."),
            ("Act 3: Thanatos: The Longing for Stillness", "The biological instinct of living matter to return to the peace of the inorganic state."),
            ("Act 4: The Clash of the Titans: Love vs. Destruction", "Eros binding humanity into community while Thanatos ceaselessly pulls it apart."),
            ("Act 5: The Affirmation of Eros", "How harnessing the life instinct shields humanity from self-annihilation.")
        ]
    },
    {
        "id": "ep_6",
        "topic": "The Psychology of Love, Attachment, and the Shadow of the Parent",
        "focus": "Why adult romantic attraction is an echo of childhood: transference, the idealization of the beloved, and unresolved caregiver wounds.",
        "thumbnail_title_1": "THE SHADOW OF LOVE",
        "thumbnail_title_2": "DESIRE & ATTACHMENT",
        "thumbnail_hook": "Why You Love Who You Love",
        "acts": [
            ("Act 1: Transference in Romance", "Falling in love not with a person, but with a childhood phantom."),
            ("Act 2: Narcissistic vs. Anaclitic Love", "Loving who you are versus loving who protects and nurtures you."),
            ("Act 3: The Madonna-Whore Dichotomy", "The tragic split between tenderness and sexual desire in human psychology."),
            ("Act 4: The Agony of Unrequited Devotion", "Why the ego surrenders its boundaries and identity to the beloved."),
            ("Act 5: Mature Intimacy: Unmasking the Beloved", "Seeing the partner truly, free from the projections of childhood ghosts.")
        ]
    },
    {
        "id": "ep_7",
        "topic": "The Oedipus Complex and the Buried Origins of Guilt",
        "focus": "The foundational psychoanalytic myth: childhood rivalry, the dread of castration, and the establishment of moral conscience.",
        "thumbnail_title_1": "BURIED GUILT",
        "thumbnail_title_2": "THE OEDIPAL SHADOW",
        "thumbnail_hook": "The Forbidden Truths of Childhood",
        "acts": [
            ("Act 1: The Tragedy of King Oedipus", "The mythic resonance of destiny, blind pride, and the unbearable truth of identity."),
            ("Act 2: The Primal Triangle: Child, Mother, and Father", "The dawn of jealousy, competition, and longing in the formative years."),
            ("Act 3: The Dread of Retaliation and Conscience", "How the fear of paternal retribution forces the internal consolidation of morals."),
            ("Act 4: Totem and Taboo: The Primal Clan", "The anthropological myth of the rebellious sons and the birth of universal law."),
            ("Act 5: Transcending the Complex", "Growing beyond the parental shadow into sovereign adulthood.")
        ]
    },
    {
        "id": "ep_8",
        "topic": "Sublimation: How Madness and Lust Become Art and Genius",
        "focus": "The supreme creative mechanism of the mind: transmuting raw libido and aggressive instincts into philosophy, art, and civilization.",
        "thumbnail_title_1": "ART OF SUBLIMATION",
        "thumbnail_title_2": "MADNESS TO GENIUS",
        "thumbnail_hook": "How Primal Desires Fuel Masterpieces",
        "acts": [
            ("Act 1: The Untamed Reservoir of Libido", "The primitive volcanic energy surging beneath human civilized behavior."),
            ("Act 2: When Repression Fails: Neurosis", "The tragic cost of merely suffocating instincts without providing an outlet."),
            ("Act 3: The Miracle of Sublimation", "How the mind redirects base drives toward cultural and intellectual heights."),
            ("Act 4: The Case of Leonardo da Vinci", "Freud's study of how maternal longing transformed into scientific and artistic perfection."),
            ("Act 5: The Sublimated Life: Crafting Beauty from Darkness", "Turning personal anguish and instinctual turmoil into enduring purpose.")
        ]
    },
    {
        "id": "ep_9",
        "topic": "The Psychopathology of Everyday Life: Slips of the Tongue and Hidden Truths",
        "focus": "Parapraxes, forgotten names, accidental blunders, and how the unconscious betrays our most guarded secrets in daily speech.",
        "thumbnail_title_1": "THE FREUDIAN SLIP",
        "thumbnail_title_2": "ACCIDENTS NEVER LIE",
        "thumbnail_hook": "What Your Tongue Betrays",
        "acts": [
            ("Act 1: There Are No Accidents in Mind", "The doctrine of psychic determinism: every word and slip has a cause."),
            ("Act 2: The Anatomy of the Slips of the Tongue", "How repressed hostility or forbidden desire hijacks the vocal cords."),
            ("Act 3: Forgetting Names and Intentions", "Why we forget the very things that cause unconscious conflict or pain."),
            ("Act 4: Bungled Actions and Accidental Losses", "Losing wedding rings and breaking gifts as unacknowledged psychic rebellion."),
            ("Act 5: The Transparent Mask: Listening to the Unconscious", "Developing psychoanalytic ear to understand what people truly mean.")
        ]
    },
    {
        "id": "ep_10",
        "topic": "Mourning and Melancholia: The Secret Anatomy of Grief and Depression",
        "focus": "The vital distinction between conscious mourning and pathological melancholia: turning unconscious rage inward against oneself.",
        "thumbnail_title_1": "MOURNING & LOSS",
        "thumbnail_title_2": "MELANCHOLIA",
        "thumbnail_hook": "Why Depression Attacks Self-Worth",
        "acts": [
            ("Act 1: The Pain of Severance", "How the psyche confronts the physical or emotional loss of a loved object."),
            ("Act 2: Normal Mourning: The Painful Withdrawal of Libido", "Releasing bonds bit by bit until the ego is once again free and uninhibited."),
            ("Act 3: Melancholia: When the Ego Attacks Itself", "The collapse of self-esteem, intense self-reproach, and delusion of worthlessness."),
            ("Act 4: The Shadow of the Object: Introjection", "Why the rage meant for the lost beloved is turned inward upon the self."),
            ("Act 5: Liberation from the Inner Executioner", "Reclaiming the ego from the clutches of buried resentment.")
        ]
    },
    {
        "id": "ep_11",
        "topic": "Totem and Taboo: The Primal Origins of Religion and Morality",
        "focus": "How ancient clan psychology, incest avoidance, and guilt over primal rebellion formed the universal bedrock of human culture.",
        "thumbnail_title_1": "TOTEM & TABOO",
        "thumbnail_title_2": "THE PRIMAL CRIME",
        "thumbnail_hook": "The Sacred Shadows of the Past",
        "acts": [
            ("Act 1: The Power of Taboo", "Forbidden actions that carry an unspoken, magnetic dread and attraction."),
            ("Act 2: The Primal Horde", "The tyranny of the dominant father and the gathering wrath of the sons."),
            ("Act 3: The Primal Feast and Remorse", "The slaying of the father and the genesis of retroactive obedience."),
            ("Act 4: The Totem Animal as Sacred Substitute", "Honoring and ritualizing the ancestor to appease unconscious guilt."),
            ("Act 5: The Eternal Re-enactment", "How modern institutions still reenact the primal drama of guilt and atonement.")
        ]
    },
    {
        "id": "ep_12",
        "topic": "The Future of an Illusion: Faith, Wish-Fulfillment, and the Search for Fatherly Protection",
        "focus": "Freud's controversial critique of religious dogmas as psychological wish-fulfillments born from childlike helplessness against nature and death.",
        "thumbnail_title_1": "THE GREAT ILLUSION",
        "thumbnail_title_2": "WISH & FEAR",
        "thumbnail_hook": "Why Man Invents Gods",
        "acts": [
            ("Act 1: The Terrors of Nature and Fate", "Human frailty before disease, earthquake, storm, and inexorable mortality."),
            ("Act 2: The Invention of Providence", "Personifying the universe into a protective father figure who rewards and punishes."),
            ("Act 3: The Psychology of Wish-Fulfillment", "Why an illusion is distinct from an error: belief born from intense emotional need."),
            ("Act 4: The Childish Fixation of Humanity", "Treating adulthood as a perpetual state of waiting for supernatural rescue."),
            ("Act 5: The Education to Reality", "Abandoning cosmic crutches and embracing science, reason, and self-reliance.")
        ]
    }
]


def _history_records():
    records = []
    seen_files = set()
    for filename in ("published_videos.json", "history.json"):
        path = os.path.join(config.BASE_DIR, filename)
        if not os.path.exists(path):
            continue
        try:
            with open(path, "r", encoding="utf-8") as handle:
                data = json.load(handle)
        except Exception:
            continue
        if not isinstance(data, list):
            continue
        for item in data:
            if not isinstance(item, dict):
                continue
            key = item.get("video_file") or (item.get("date", "") + str(item.get("episode", "")))
            if key in seen_files:
                continue
            seen_files.add(key)
            records.append(item)
    return records


def load_history_topics():
    topics = []
    seen = set()
    for record in _history_records():
        topic = (record.get("topic") or "").strip()
        key = topic.lower()
        if topic and key not in seen:
            seen.add(key)
            topics.append(topic)
    return topics


def load_history_hashes():
    return {record["dialogue_hash"] for record in _history_records() if record.get("dialogue_hash")}


def generate_full_podcast_story(target_minutes=20.0, topic=None, ep_num=1):
    print(f"[StoryGenerator] Preparing an original episode #{ep_num} (Target: {target_minutes:.1f} mins)...")
    return generate_story(
        ep_num=ep_num,
        curriculum=FREUD_CURRICULUM,
        past_topics=load_history_topics(),
        past_hashes=load_history_hashes(),
        topic=topic,
        target_minutes=target_minutes,
    )


def generate_metadata(topic, total_duration_sec, chapters, ep_num=1, story=None):
    payload = dict(story or {})
    payload["topic"] = payload.get("topic") or topic
    payload["chapters"] = chapters
    return build_metadata(payload, total_duration_sec, ep_num)
