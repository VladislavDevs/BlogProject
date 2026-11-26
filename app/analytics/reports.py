import pandas as pd
import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
import io
from sqlalchemy.orm import Session
from app.models.post import Post


def generate_posts_activity_chart(db: Session):
    posts = db.query(Post.created_at).all()
    dates = [p[0] for p in posts]
    df = pd.DataFrame(dates, columns=["created_at"])

    plt.figure(figsize=(10, 5))
    if not df.empty:
        df['date'] = pd.to_datetime(df['created_at']).dt.date
        activity = df.groupby('date').size()
        activity.plot(kind='bar', color='skyblue')
        plt.title("Количество постов по дням")
    else:
        plt.text(0.5, 0.5, 'Нет данных для отображения', ha='center', va='center')
        plt.title("Активность постов")

    plt.xlabel("Дата")
    plt.ylabel("Количество")
    plt.tight_layout()

    buf = io.BytesIO()
    plt.savefig(buf, format='png')
    buf.seek(0)
    plt.close()
    return buf