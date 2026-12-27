from trading_bot import pc_link


def raw(ts):
    return pc_link.encode(ts, [], [])


def test_alerte_une_seule_fois_puis_retour():
    t0 = 1_800_000_000
    assert pc_link.watch(raw(t0), t0 + 60, None) == (None, None)            # PC vivant
    assert pc_link.watch(raw(t0), t0 + 11 * 60, None) == (None, None)       # pas encore 15 min
    assert pc_link.watch(raw(t0), t0 + 16 * 60, None) == ("down", t0)       # alerte
    assert pc_link.watch(raw(t0), t0 + 3 * 3600, t0) == (None, t0)          # pas de répétition
    assert pc_link.watch(raw(t0 + 4 * 3600), t0 + 4 * 3600 + 30, t0) == ("up", None)


def test_variable_absente_ou_tres_vieille():
    assert pc_link.watch(None, 1_800_000_000, None) == (None, None)
    assert pc_link.watch(raw(1_800_000_000), 1_800_000_000 + 5 * 86400, None) == (None, None)


def test_rappels_tant_que_le_pc_reste_arrete():
    t0, day = 1_800_000_000, 86400
    assert pc_link.watch(raw(t0), t0 + 20 * 3600, t0, t0 + 900) == (None, t0)          # moins d'un jour
    assert pc_link.watch(raw(t0), t0 + day + 900, t0, t0 + 900) == ("down", t0)        # rappel du lendemain
    assert pc_link.watch(raw(t0), t0 + 10 * day, t0, t0 + 8 * day) == (None, t0)       # puis un par semaine
    assert pc_link.watch(raw(t0), t0 + 43 * day, t0, None) == ("down", t0)             # ancienne coupure sans rappel
