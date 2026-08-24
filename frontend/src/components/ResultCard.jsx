function ResultCard({ result }) {
  const analysis = result.analysis; const score = analysis.engagement_score || 0;
  const scoreLabel = score >= 75 ? "Strong potential" : score >= 50 ? "Good foundation" : "Room to grow";
  const copyCaption = async () => { try { await navigator.clipboard.writeText(analysis.improved_caption); } catch { } };
  const sections = [["Tone", analysis.tone], ["Target audience", analysis.target_audience], ["Strengths", analysis.strengths], ["Opportunities", analysis.weaknesses], ["Suggestions", analysis.suggestions]];
  return <section className="result-card"><div className="result-heading"><span>Analysis result</span><button className="copy-btn" onClick={copyCaption}>Copy caption</button></div>
    <div className="score-section"><div><h3>Engagement score</h3><p>{scoreLabel}</p></div><div className="score-number">{score}<small>/100</small></div><div className="progress-bar"><div className="progress-fill" style={{ width: `${score}%` }} /></div></div>
    {sections.map(([title, value]) => <div className="info-box" key={title}><h3>{title}</h3>{Array.isArray(value) ? <ul>{value.map((item) => <li key={item}>{item}</li>)}</ul> : <p>{value}</p>}</div>)}
    <div className="info-box"><h3>Improved caption</h3><p>{analysis.improved_caption}</p></div><div className="info-box"><h3>Suggested hashtags</h3><div className="hashtags">{analysis.hashtags?.map((tag) => <span key={tag} className="tag">{tag}</span>)}</div></div></section>;
}
export default ResultCard;
