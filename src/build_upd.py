import duckdb
import io
from torchvision import transforms
from load_mnist import load_mnist

def main():
    con = duckdb.connect("outputs/mnist.upd")

    # Dataset logique
    con.execute("""
        INSERT INTO datasets VALUES (
            'mnist_v1',
            'MNIST handwritten digits',
            'image.grayscale.28x28',
            '{"source":"yann.lecun.com","split":"train"}'
        )
    """)

    mnist = load_mnist()
    to_pil = transforms.ToPILImage()

    for i, (img, label) in enumerate(mnist):
        media_id = f"mnist_img_{i}"
        entry_id = f"entry_{i}"
        ann_id = f"ann_{i}"

        # Image → PNG bytes
        buf = io.BytesIO()
        to_pil(img).save(buf, format="PNG")

        con.execute("""
            INSERT INTO medias VALUES (?, ?, ?, ?)
        """, (media_id, "image", "image/png", buf.getvalue()))

        con.execute("""
            INSERT INTO entries VALUES (?, ?, ?, ?)
        """, (
            entry_id,
            "mnist_v1",
            f"local:{media_id}",
            '{"split":"train"}'
        ))

        con.execute("""
            INSERT INTO annotations VALUES (?, ?, ?, ?, ?, ?)
        """, (
            ann_id,
            entry_id,
            "classification",
            "{}",
            f'{{"label": {label}}}',
            '{"confidence":1.0}'
        ))

        if i % 5000 == 0:
            print(f"Inserted {i} entries")

    con.close()
    print("MNIST fully encapsulated as UPD")

if __name__ == "__main__":
    main()