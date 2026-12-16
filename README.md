# Shogimon Fairy-Stockfish source

The browser demo uses the Faerie Chess engine fork at https://github.com/mj1719/Faerie-Chess, published at commit 7d185e99f1d753304d57c77d8b77e0ca1234cd03. This archive contains the engine source used for the build, including the existing WebAssembly bridge. The engine code and bridge are covered by the GNU GPL. See engine-source/Copying.txt and engine-source/AUTHORS.

The Shogimon board adapter and the worker are in shogimon-demo-template.html. The embedded worker searches at depth 16 with classical evaluation. Large-board support enables the 10×8 board. Precomputed move tables keep startup practical. The solo King-versus-Tiger encounter also checks exact capture outcomes on its board. It prefers a westward retreat near the eastern edge when the King closes from the west and the retreat gives the same outcome. The party can deploy a recruit beside the King and move it on later turns. The action that starts an encounter also spends a turn. The Frog, Blind Tiger and Elephant use distinct movement rules on the three eastbound boards. The Stone Room on the fourth board contains a Knight, a Ferz and a Wazir. All remaining enemies share one Fairy-Stockfish move per turn and remain active until the room is cleared. The west gate closes behind the King and reopens after the final capture. A Silver General can be recruited in the grasslands immediately north of the Elephant. Wild Silver Generals face south and deployed allies face north. The engine sees deployed allies, and the fork supports capture-based extinction rules for each side so the King’s capture ends play even if allies survive.

With Emscripten 4.0.10 active, rebuild from the root of this extracted archive.

```sh
make -C engine-source/src -f Makefile_web -j4 wasm \
  COMMON='-std=c++17 -O2 -DNDEBUG -DNNUE_EMBEDDING_OFF -DLARGEBOARDS -DPRECOMPUTED_MAGICS'
python3 pack-demo.py web-phase1/engine/faerie-engine shogimon-demo.html
```

Open the resulting HTML in a browser. It contains both the engine and the game. The preview can run the same engine in the page when its settings prevent worker creation.
