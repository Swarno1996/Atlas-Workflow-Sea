# Monthly Spotify Track Archiving

Archives and classifies monthly Spotify tracks into playlists.

**Function:** Personal productivity / personal and fun  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Google Sheets, Spotify  
**AI:** AI nodes, Anthropic  
**Credentials to create:** anthropicApi, googleSheetsOAuth2Api, spotifyOAuth2Api  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Retrieve relevant info"]:::act
    n1[["Batch preparation"]]:::code
    n2["Get Track details"]:::act
    n3["Split Out"]:::act
    n4>"Anthropic Chat Model"]:::ai
    n5["Get Playlist"]:::act
    n6["Get Tracks"]:::act
    n7>"Structured Output Parser"]:::ai
    n8["Playlists informations"]:::act
    n9["Filter my playlist"]:::act
    n10["Split Out1"]:::act
    n11[["Batch preparation1"]]:::code
    n12["Merge"]:::act
    n13["Simplify Tracks informations"]:::act
    n14["Limit"]:::act
    n15["Get logged tracks"]:::act
    n16["Excluding logged tracks"]:::act
    n17["Filter"]:::act
    n18["Split Out2"]:::act
    n19["Manual Verification"]:::act
    n20["Spotify"]:::act
    n21[["Aggregate by 200 tracks"]]:::code
    n22(["Monthly Trigger"]):::trig
    n23["Get logged playlists"]:::act
    n24["Log new tracks"]:::act
    n25["Log new playlists"]:::act
    n26["Excluding logged playlists"]:::act
    n27["Limit2"]:::act
    n28["Classify new tracks"]:::act
    n29>"Basic LLM Chain - AI Classification"]:::ai
    n14 --> n15
    n12 --> n13
    n17 --> n11
    n27 --> n23
    n3 --> n12
    n6 --> n0
    n10 --> n18
    n10 --> n17
    n18 --> n19
    n5 --> n9
    n22 --> n5
    n22 --> n6
    n1 --> n2
    n2 --> n3
    n15 --> n16
    n11 --> n20
    n9 --> n8
    n28 --> n21
    n28 --> n19
    n4 -.-> n29
    n23 --> n26
    n8 --> n26
    n8 --> n27
    n0 --> n1
    n0 --> n12
    n21 --> n29
    n16 --> n24
    n16 --> n28
    n7 -.-> n29
    n26 --> n25
    n13 --> n14
    n13 --> n16
    n29 --> n10
    classDef trig fill:#efe5cf,stroke:#2a2018,color:#2a2018
    classDef dec fill:#fff8e8,stroke:#9a2a1c,color:#2a2018
    classDef code fill:#e6efe9,stroke:#2f5d50,color:#1d332c
    classDef store fill:#e9e4f2,stroke:#4b3d78,color:#2a2240
    classDef sub fill:#e3edf5,stroke:#2b4f6e,color:#1c3247
    classDef ai fill:#f6e7e1,stroke:#9a2a1c,color:#3d1a12
    classDef act fill:#ffffff,stroke:#6b5f50,color:#2a2018
```

## Before you run it

The GTM-Atlas linter flags these; fix them for production use:

- E-04 'Get Track details' carries a credential id from another instance; reselect it after import
- E-05 'Get Track details' has neither retry nor an error path
- E-05 'Get Track details' has no timeout
- E-04 'Anthropic Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Get Playlist' carries a credential id from another instance; reselect it after import
- E-04 'Get Tracks' carries a credential id from another instance; reselect it after import
- E-04 'Get logged tracks' carries a credential id from another instance; reselect it after import
- E-04 'Spotify' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Monthly%20Spotify%20Track%20Archiving%20and%20Playlist%20Classification.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
